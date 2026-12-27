#!/usr/bin/env python3
"""Permanent read-only auditor for all CodeHub published posts, manifests, logs, media, and state."""

from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
import autonomous_ops  # noqa: E402
import codehub_schema  # noqa: E402


def _load_mod(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def audit_all(root: Path = ROOT) -> dict:
    pub_dir = root / "published"
    log_path = root / "logs" / "publication_history.jsonl"
    state_path = root / "state" / "scheduler_state.json"
    hist_path = root / "state" / "topic_history.json"
    cfg = autonomous_ops.load_config(root / "config" / "autonomous_config.json")

    rtl_mod = _load_mod(
        "rtl_format_check",
        root / ".agents" / "skills" / "persian-rtl-formatting" / "scripts" / "rtl_format_check.py",
    )
    hw_mod = _load_mod(
        "lint_human_writing",
        root / ".agents" / "skills" / "human-writing" / "scripts" / "lint_human_writing.py",
    )
    pub_mod = _load_mod(
        "publish_telegram",
        root / ".agents" / "skills" / "telegram-approval-publishing" / "scripts" / "publish_telegram.py",
    )

    pub_dirs = sorted(p for p in pub_dir.iterdir() if p.is_dir())
    log_entries = [
        json.loads(line)
        for line in log_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    log_by_slug: dict[str, list[dict]] = defaultdict(list)
    for e in log_entries:
        log_by_slug[e["slug"]].append(e)

    issues: dict[str, list[str]] = defaultdict(list)
    cats: Counter[str] = Counter()
    auds: Counter[str] = Counter()
    creds: Counter[str] = Counter()
    raw_hashtags: Counter[str] = Counter()
    manifest_ok = 0
    manifest_bad = 0
    rendered_lens: list[int] = []

    # Log-level checks
    for slug, entries in sorted(log_by_slug.items()):
        if len(entries) > 1:
            issues["duplicate_log_entry"].append(f"{slug}: {len(entries)} entries ({[e.get('message_id') for e in entries]})")

    prev_dt: dt.datetime | None = None
    for e in sorted(log_entries, key=lambda x: x.get("published_at", "")):
        ts = autonomous_ops.parse_iso(e.get("published_at"))
        if ts:
            if prev_dt is not None:
                delta = (ts - prev_dt).total_seconds()
                if delta < int(cfg.get("min_cooldown_seconds", 3000)):
                    issues["cooldown_violation"].append(
                        f"{e['slug']} (msg {e.get('message_id')}): {int(delta)}s after previous post"
                    )
            prev_dt = ts

    for d in pub_dirs:
        slug = d.name
        if slug.startswith("_test_"):
            issues["test_slug_published"].append(slug)
        if not re.match(r"^\d{4}-\d{2}-\d{2}_", slug):
            issues["slug_missing_date_prefix"].append(slug)
        post_p = d / "post.html"
        meta_p = d / "meta.json"
        man_p = d / "manifest.json"
        rev_p = d / "review.md"
        if not post_p.exists() or not meta_p.exists():
            issues["legacy_or_incomplete_archive"].append(slug)
            continue

        raw_html = post_p.read_text(encoding="utf-8")
        raw_meta = json.loads(meta_p.read_text(encoding="utf-8"))
        canon = codehub_schema.canonicalize_meta(raw_meta, slug=slug, post_html=raw_html)
        cats[canon["category"] or "MISSING"] += 1
        auds[canon["audience"] or "MISSING"] += 1
        creds[canon["credibility_status"] or "MISSING"] += 1

        if not rev_p.exists():
            issues["missing_review_md"].append(slug)
        else:
            rev_errs = pub_mod.check_review_pass(d)
            if rev_errs:
                issues["review_not_pass"].append(f"{slug}: {rev_errs[0]}")

        if man_p.exists():
            mf = json.loads(man_p.read_text(encoding="utf-8"))
            mpaths: list[Path] = []
            missing_mf_media = False
            for mp in mf.get("media_paths", []):
                fp = (root / mp).resolve()
                if not fp.exists():
                    missing_mf_media = True
                    issues["missing_manifest_media"].append(f"{slug}: {mp}")
                    break
                mpaths.append(fp)
            if not missing_mf_media:
                live_hash = pub_mod.compute_manifest_hash(
                    mf["chat_id"], mf.get("parse_mode", "HTML"), raw_html, mpaths
                )
                if live_hash == mf.get("sha256"):
                    manifest_ok += 1
                else:
                    manifest_bad += 1
                    issues["manifest_sha256_mismatch"].append(
                        f"{slug}: live={live_hash[:10]} != manifest={str(mf.get('sha256'))[:10]}"
                    )

        for mp in canon["media_paths"]:
            if not (root / mp).exists():
                if (root / "drafts" / slug / mp).exists():
                    issues["media_stored_in_drafts_only"].append(f"{slug}: {mp}")
                else:
                    issues["missing_media_file"].append(f"{slug}: {mp}")
            else:
                for mi in codehub_schema.validate_media_file(root / mp):
                    issues["media_format_issue"].append(f"{slug}: {mi}")

        rlen, u16, _ = codehub_schema.render_length(raw_html)
        rendered_lens.append(rlen)
        cap = int(cfg.get("max_rendered_chars_with_code", 900) if re.search(r"<pre\b", raw_html, re.I) else cfg.get("max_rendered_chars", 750))
        if u16 > 1024 and canon["media_paths"]:
            issues["over_telegram_1024_caption"].append(f"{slug}: utf16={u16}")
        elif rlen > cap:
            issues["over_editorial_char_cap"].append(f"{slug}: {rlen} > {cap}")

        for e in pub_mod.validate_html_tags(raw_html):
            issues["html_issue"].append(f"{slug}: {e}")
        for e in rtl_mod.validate_rtl(raw_html):
            if "ZWNJ (U+200C)" in e and "Hashtag" in e:
                issues["hashtag_zwnj_broken"].append(f"{slug}: {e}")
            else:
                issues["rtl_or_orthography"].append(f"{slug}: {e}")
        for e in hw_mod.lint_text(raw_html):
            issues["human_writing"].append(f"{slug}: {e}")
        for u in codehub_schema.extract_urls_from_html(raw_html):
            for ue in codehub_schema.validate_url_quality(u):
                issues["url_quality"].append(f"{slug}: {ue}")
        for h in codehub_schema.extract_hashtags(raw_html):
            raw_hashtags[f"#{h}"] += 1

        if not (root / "research" / f"{slug}.md").exists() and not canon["research_notes"]:
            issues["missing_research_notes"].append(slug)

    hist = json.loads(hist_path.read_text(encoding="utf-8")) if hist_path.exists() else {}
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
    hist_pub = hist.get("published", [])

    return {
        "published_dirs": len(pub_dirs),
        "log_entries": len(log_entries),
        "manifest_integrity": {"ok": manifest_ok, "bad": manifest_bad},
        "rendered_length": {
            "min": min(rendered_lens) if rendered_lens else 0,
            "avg": round(sum(rendered_lens) / len(rendered_lens), 1) if rendered_lens else 0,
            "max": max(rendered_lens) if rendered_lens else 0,
        },
        "categories": dict(cats.most_common()),
        "audiences": dict(auds.most_common()),
        "credibility": dict(creds.most_common()),
        "topic_history": {
            "total": len(hist_pub),
            "empty_sources": sum(1 for x in hist_pub if not x.get("sources")),
            "empty_category": sum(1 for x in hist_pub if not (x.get("category") or x.get("pillar"))),
            "empty_audience": sum(1 for x in hist_pub if not x.get("audience")),
            "errors": len(hist.get("errors", [])),
            "rejected": len(hist.get("rejected", [])),
        },
        "scheduler_state": {
            "totals": state.get("totals"),
            "in_progress": state.get("in_progress"),
            "uncertain_delivery": state.get("uncertain_delivery"),
            "last_message_id": state.get("last_message_id"),
        },
        "issue_counts": {k: len(v) for k, v in sorted(issues.items())},
        "issues": dict(sorted(issues.items())),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit all CodeHub published posts and state.")
    parser.add_argument("--json", action="store_true", help="Output full JSON report")
    parser.add_argument("--limit", type=int, default=10, help="Max sample entries per issue category in text mode")
    args = parser.parse_args()

    report = audit_all()
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0

    print(
        f"CodeHub Published Audit: {report['published_dirs']} archives, "
        f"{report['log_entries']} log entries, "
        f"manifests {report['manifest_integrity']['ok']} OK / {report['manifest_integrity']['bad']} BAD"
    )
    print(f"Length (chars): {report['rendered_length']}")
    print(f"Categories: {report['categories']}")
    print(f"Audiences: {report['audiences']}")
    print(f"Credibility: {report['credibility']}")
    print(f"Topic History: {report['topic_history']}")
    print(f"Scheduler State: {report['scheduler_state']}")
    print("\nIssues:")
    for k, vals in report["issues"].items():
        print(f"  [{k}] ({len(vals)}):")
        for v in vals[: args.limit]:
            print(f"    - {v}")
        if len(vals) > args.limit:
            print(f"    ... and {len(vals) - args.limit} more")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
