#!/usr/bin/env python3
"""Persistent state, anti-flood scheduler guard, topic history, editorial balance, health check, and daily summary for CodeHub."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
import codehub_schema  # noqa: E402

CONFIG_PATH = ROOT / "config" / "autonomous_config.json"
DEFAULT_STATE_DIR = Path(os.environ["CODEHUB_STATE_DIR"]).resolve() if os.environ.get("CODEHUB_STATE_DIR") else (ROOT / "state")
STATE_DIR = DEFAULT_STATE_DIR
STATE_FILE = STATE_DIR / "scheduler_state.json"
HISTORY_FILE = STATE_DIR / "topic_history.json"
PUB_LOG_FILE = ROOT / "logs" / "publication_history.jsonl"
DAILY_SUMMARY_DIR = ROOT / "logs" / "daily_summaries"
RADAR_FILE = ROOT / "research" / "topic_radar.md"

STOPWORDS = {
    "the", "a", "an", "of", "to", "in", "on", "for", "and", "or", "with", "by",
    "is", "are", "its", "new", "from", "that", "as", "at", "now", "announces",
    "launches", "releases", "unveils", "reports", "says", "update", "updates",
}

FOLLOWUP_KEYWORDS = {
    "patch", "patched", "fix", "fixed", "mitigation", "update", "updated",
    "exploited", "kev", "aftermath", "breach", "postmortem", "analysis",
    "remediation", "advisory", "v2", "amendment", "ruling", "appeal",
}


def load_dotenv() -> None:
    """Load key=value pairs from ROOT/.env (or the main git worktree's .env when running in a worktree)."""
    env_file = ROOT / ".env"
    if not env_file.exists():
        # Gitignored .env is absent in isolated git worktrees; fall back to primary worktree via gitdir
        git_entry = ROOT / ".git"
        if git_entry.is_file():
            try:
                content = git_entry.read_text(encoding="utf-8").strip()
                if content.startswith("gitdir:"):
                    gd = Path(content.split(":", 1)[1].strip())
                    # .../repo/.git/worktrees/<name> -> .../repo/.env
                    if gd.parent.name == "worktrees" and gd.parent.parent.name == ".git":
                        cand = gd.parent.parent.parent / ".env"
                        if cand.exists():
                            env_file = cand
            except OSError:
                pass
    if not env_file.exists():
        return
    for raw_line in env_file.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = val


def load_config(config_path: Path = CONFIG_PATH) -> dict:
    defaults = {
        "channel_handle": "@codeeehub",
        "timezone": os.environ.get("CODEHUB_TIMEZONE", "Asia/Tehran"),
        "publish_interval_seconds": 14400,
        "min_cooldown_seconds": 12600,
        "lock_stale_seconds": 2700,
        "autonomous_publishing_enabled": True,
        "require_media": True,
        "require_research_notes": True,
        "max_rendered_chars": 750,
        "max_rendered_chars_with_code": 900,
        "max_posts_per_run": 1,
        "max_story_age_days": 10,
        "duplicate_title_jaccard_threshold": 0.55,
    }
    if config_path.exists():
        data = json.loads(config_path.read_text(encoding="utf-8"))
        defaults.update(data)
    if os.environ.get("CODEHUB_TIMEZONE"):
        defaults["timezone"] = os.environ["CODEHUB_TIMEZONE"]
    return defaults


def atomic_write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def now_utc() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def parse_iso(ts: str | None) -> dt.datetime | None:
    if not ts:
        return None
    try:
        parsed = dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=dt.timezone.utc)
        return parsed.astimezone(dt.timezone.utc)
    except ValueError:
        return None


def norm_url(u: str) -> str:
    """Delegate to canonical URL normalizer (fixes .lstrip('www.') & preserves ?id=CVE-...)."""
    return codehub_schema.norm_url(u)


def title_tokens(title: str) -> set[str]:
    words = re.findall(r"[a-z0-9\u0600-\u06ff]+", title.lower())
    return {w for w in words if len(w) > 1 and w not in STOPWORDS}


def title_similarity(a: str, b: str) -> float:
    ta, tb = title_tokens(a), title_tokens(b)
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / len(ta | tb)


def load_state(state_file: Path = STATE_FILE) -> dict:
    if state_file.exists():
        return json.loads(state_file.read_text(encoding="utf-8"))
    return {
        "schema_version": 2,
        "last_run_started_at": None,
        "last_run_completed_at": None,
        "last_publish_at": None,
        "last_published_slug": None,
        "last_message_id": None,
        "next_due_at": None,
        "in_progress": None,
        "uncertain_delivery": None,
        "consecutive_failures": 0,
        "totals": {
            "runs": 0,
            "published": 0,
            "failed": 0,
            "skipped_cooldown": 0,
            "duplicates_blocked": 0,
            "quality_failures": 0,
            "completed_no_publish": 0,
        },
        "recent_runs": [],
    }


def load_history(history_file: Path = HISTORY_FILE) -> dict:
    if history_file.exists():
        return json.loads(history_file.read_text(encoding="utf-8"))
    return {
        "schema_version": 2,
        "published": [],
        "rejected": [],
        "errors": [],
    }


def _build_history_record(slug: str, meta_raw: dict, post_html: str, log_rec: dict) -> dict:
    canon = codehub_schema.canonicalize_meta(meta_raw, slug=slug, post_html=post_html)
    return {
        "slug": slug,
        "title": canon["title"],
        "category": canon["category"],
        "pillar": canon["category"],
        "audience": canon["audience"],
        "credibility_status": canon["credibility_status"],
        "sources": canon["sources"],
        "cve_ids": canon["cve_ids"],
        "media_paths": canon["media_paths"],
        "event_date": canon["event_date"],
        "publication_date": canon["publication_date"],
        "sha256": log_rec.get("sha256", ""),
        "message_id": log_rec.get("message_id"),
        "published_at": log_rec.get("published_at", ""),
    }


def seed_history_from_workspace(
    history_file: Path = HISTORY_FILE,
    pub_log_file: Path = PUB_LOG_FILE,
    published_dir: Path = ROOT / "published",
    refresh_existing: bool = False,
) -> dict:
    """Ensure already-published CodeHub posts are present in persistent topic_history.json.

    When refresh_existing=True, backfills canonical category, audience, credibility_status,
    sources (union of meta.json + post.html), and cve_ids on existing entries while preserving
    original published_at, message_id, and sha256.
    """
    history = load_history(history_file)
    history["schema_version"] = 2

    # Deduplicate existing entries by slug (keep latest record with message_id)
    by_slug: dict[str, dict] = {}
    for item in history.get("published", []):
        s = item.get("slug")
        if not s:
            continue
        prev = by_slug.get(s)
        if prev is None or (item.get("message_id") and not prev.get("message_id")):
            by_slug[s] = dict(item)

    log_by_slug: dict[str, dict] = {}
    if pub_log_file.exists():
        for line in pub_log_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
                if rec.get("slug"):
                    # Preserve latest logged entry per slug
                    log_by_slug[rec["slug"]] = rec
            except json.JSONDecodeError:
                continue

    if published_dir.exists():
        for d in sorted(published_dir.iterdir()):
            if not d.is_dir() or d.name.startswith("_test_"):
                continue
            slug = d.name
            meta_raw = {}
            if (d / "meta.json").exists():
                meta_raw = json.loads((d / "meta.json").read_text(encoding="utf-8"))
            post_html = ""
            if (d / "post.html").exists():
                post_html = (d / "post.html").read_text(encoding="utf-8")
            elif (d / "ipok-post.md").exists():
                post_html = (d / "ipok-post.md").read_text(encoding="utf-8")
                if not meta_raw:
                    meta_raw = {
                        "slug": slug,
                        "title": "ipok.io VPN & IP Security Check (Legacy Archive)",
                        "category": "Cybersecurity & Privacy",
                        "audience": "General technology audience",
                        "credibility_status": "Confirmed",
                        "sources": ["https://ipok.io"],
                        "media_paths": [f"published/{slug}/ipok-post.jpg"]
                        if (d / "ipok-post.jpg").exists()
                        else [],
                    }
            log_rec = log_by_slug.get(slug, {})
            if slug not in by_slug:
                by_slug[slug] = _build_history_record(slug, meta_raw, post_html, log_rec)
            elif refresh_existing:
                existing = by_slug[slug]
                rebuilt = _build_history_record(slug, meta_raw, post_html, log_rec)
                # Preserve recorded publish metadata if already present
                for keep in ("published_at", "message_id", "sha256"):
                    if existing.get(keep) and not rebuilt.get(keep):
                        rebuilt[keep] = existing[keep]
                # Merge sources uniquely without dropping previously stored URLs
                merged_sources = list(existing.get("sources") or [])
                for u in rebuilt["sources"]:
                    if u not in merged_sources:
                        merged_sources.append(u)
                rebuilt["sources"] = merged_sources
                rebuilt["cve_ids"] = sorted(set(existing.get("cve_ids") or []) | set(rebuilt["cve_ids"]))
                if not rebuilt["category"] and existing.get("pillar"):
                    rebuilt["category"] = codehub_schema.canonicalize_category(existing["pillar"])
                    rebuilt["pillar"] = rebuilt["category"]
                if not rebuilt["audience"] and existing.get("audience"):
                    rebuilt["audience"] = existing["audience"]
                by_slug[slug] = rebuilt

    for slug, rec in log_by_slug.items():
        if slug not in by_slug and not slug.startswith("_test_"):
            by_slug[slug] = {
                "slug": slug,
                "title": slug,
                "category": "",
                "pillar": "",
                "audience": "",
                "credibility_status": "",
                "sources": [],
                "cve_ids": codehub_schema.extract_cve_ids(slug),
                "media_paths": [],
                "event_date": "",
                "publication_date": "",
                "sha256": rec.get("sha256", ""),
                "message_id": rec.get("message_id"),
                "published_at": rec.get("published_at", ""),
            }

    history["published"] = sorted(
        by_slug.values(),
        key=lambda x: (x.get("published_at") or "", x.get("slug") or ""),
    )
    atomic_write_json(history_file, history)
    return history


def check_duplicate(
    slug: str,
    title: str,
    sources: list[str],
    sha256: str = "",
    history_file: Path = HISTORY_FILE,
    threshold: float = 0.55,
    extra_text: str = "",
) -> tuple[bool, str]:
    """Return (is_duplicate, reason)."""
    history = load_history(history_file)
    cand_urls = {n for u in sources if (n := norm_url(u))}
    cand_cves = set(codehub_schema.extract_cve_ids([title, *sources, extra_text]))
    title_toks = title_tokens(title)
    is_followup = bool(title_toks & FOLLOWUP_KEYWORDS)

    for item in history.get("published", []):
        if slug and item.get("slug") == slug:
            return True, f"Duplicate slug already published: {slug}"
        if sha256 and item.get("sha256") and item.get("sha256") == sha256:
            return True, f"Duplicate content SHA-256 already published ({item.get('slug')})"
        prev_urls = {n for u in item.get("sources", []) if (n := norm_url(u))}
        overlap = cand_urls & prev_urls
        if overlap:
            return (
                True,
                f"Duplicate canonical source URL already published in {item.get('slug')}: {sorted(overlap)[0]}",
            )
        prev_cves = set(item.get("cve_ids") or codehub_schema.extract_cve_ids([item.get("title", ""), *(item.get("sources") or [])]))
        cve_overlap = cand_cves & prev_cves
        if cve_overlap and not is_followup:
            return (
                True,
                f"Duplicate CVE already covered in {item.get('slug')}: {sorted(cve_overlap)[0]} (use follow-up/update framing only for material new developments)",
            )
        if title and item.get("title"):
            sim = title_similarity(title, item["title"])
            if sim >= threshold:
                return (
                    True,
                    f"High title similarity ({sim:.2f}) with published post {item.get('slug')}: {item.get('title')}",
                )

    return False, "Unique topic"


def check_due(
    state_file: Path = STATE_FILE,
    config_path: Path = CONFIG_PATH,
    min_cooldown_override: int | None = None,
    force: bool = False,
) -> tuple[bool, str, dict]:
    """Check whether a new scheduled run is due without risking duplicate/flood posts."""
    cfg = load_config(config_path)
    state = load_state(state_file)
    now = now_utc()

    if state.get("uncertain_delivery"):
        return (
            False,
            f"BLOCKED: Previous delivery has uncertain timeout state ({state['uncertain_delivery']}). Verify channel delivery before clearing.",
            state,
        )

    in_prog = state.get("in_progress")
    if in_prog:
        started = parse_iso(in_prog.get("started_at"))
        stale_sec = int(cfg.get("lock_stale_seconds", 2700))
        if started and (now - started).total_seconds() < stale_sec:
            return (
                False,
                f"SKIPPED: Another run is currently in progress (started {in_prog.get('started_at')}, pid={in_prog.get('pid')}).",
                state,
            )
        # Recover stale lock safely
        state["in_progress"] = None
        atomic_write_json(state_file, state)

    if force:
        return True, "DUE (forced)", state

    cooldown = (
        min_cooldown_override
        if min_cooldown_override is not None
        else int(cfg.get("min_cooldown_seconds", 12600))
    )
    last_pub = parse_iso(state.get("last_publish_at"))
    if last_pub:
        elapsed = (now - last_pub).total_seconds()
        if elapsed < cooldown:
            remaining = int(cooldown - elapsed)
            return (
                False,
                f"SKIPPED_COOLDOWN: Last publish was {int(elapsed)}s ago (< {cooldown}s cooldown; {remaining}s remaining).",
                state,
            )

    return True, "DUE", state


def acquire_run_lock(state_file: Path = STATE_FILE, run_id: str = "") -> dict:
    state = load_state(state_file)
    now = now_utc()
    state["in_progress"] = {
        "run_id": run_id or f"run-{int(now.timestamp())}",
        "pid": os.getpid(),
        "started_at": now.isoformat(),
    }
    state["last_run_started_at"] = now.isoformat()
    state["totals"]["runs"] = int(state["totals"].get("runs", 0)) + 1
    atomic_write_json(state_file, state)
    return state


def record_run_result(
    status: str,
    slug: str = "",
    message_id: int | None = None,
    detail: str = "",
    state_file: Path = STATE_FILE,
    config_path: Path = CONFIG_PATH,
    clear_lock: bool = True,
) -> dict:
    cfg = load_config(config_path)
    state = load_state(state_file)
    now = now_utc()
    interval = int(cfg.get("publish_interval_seconds", 14400))

    if clear_lock:
        state["in_progress"] = None
    state["last_run_completed_at"] = now.isoformat()

    totals = state.setdefault("totals", {})
    if status == "published":
        state["last_publish_at"] = now.isoformat()
        state["last_published_slug"] = slug
        state["last_message_id"] = message_id
        state["next_due_at"] = (now + dt.timedelta(seconds=interval)).isoformat()
        state["consecutive_failures"] = 0
        state["uncertain_delivery"] = None
        totals["published"] = int(totals.get("published", 0)) + 1
    elif status == "uncertain_timeout":
        state["uncertain_delivery"] = {
            "slug": slug,
            "at": now.isoformat(),
            "detail": detail,
        }
        state["consecutive_failures"] = int(state.get("consecutive_failures", 0)) + 1
        totals["failed"] = int(totals.get("failed", 0)) + 1
    elif status == "skipped_cooldown":
        totals["skipped_cooldown"] = int(totals.get("skipped_cooldown", 0)) + 1
    elif status == "duplicate_blocked":
        totals["duplicates_blocked"] = int(totals.get("duplicates_blocked", 0)) + 1
    elif status == "quality_failed":
        totals["quality_failures"] = int(totals.get("quality_failures", 0)) + 1
        state["consecutive_failures"] = int(state.get("consecutive_failures", 0)) + 1
    elif status == "completed_no_publish":
        totals["completed_no_publish"] = int(totals.get("completed_no_publish", 0)) + 1
    else:
        state["consecutive_failures"] = int(state.get("consecutive_failures", 0)) + 1
        totals["failed"] = int(totals.get("failed", 0)) + 1

    entry = {
        "at": now.isoformat(),
        "status": status,
        "slug": slug,
        "message_id": message_id,
        "detail": detail,
    }
    state["recent_runs"] = (state.get("recent_runs", []) + [entry])[-50:]
    atomic_write_json(state_file, state)
    return state


def record_rejection(
    topic_title: str,
    category: str,
    reason: str,
    history_file: Path = HISTORY_FILE,
) -> None:
    history = load_history(history_file)
    history["rejected"].append(
        {
            "at": now_utc().isoformat(),
            "topic_title": topic_title,
            "category": codehub_schema.canonicalize_category(category),
            "reason": reason,
        }
    )
    history["rejected"] = history["rejected"][-200:]
    atomic_write_json(history_file, history)


def record_error(
    stage: str,
    detail: str,
    slug: str = "",
    history_file: Path = HISTORY_FILE,
) -> None:
    history = load_history(history_file)
    history["errors"].append(
        {
            "at": now_utc().isoformat(),
            "stage": stage,
            "slug": slug,
            "detail": detail,
        }
    )
    history["errors"] = history["errors"][-200:]
    atomic_write_json(history_file, history)


def editorial_balance_report(
    history_file: Path = HISTORY_FILE,
    window: int = 30,
) -> dict:
    """Compute rolling-window category, audience, and GitHub-only balance vs EDITORIAL_MIX.md."""
    history = load_history(history_file)
    items = sorted(
        history.get("published", []),
        key=lambda x: (x.get("published_at") or "", x.get("slug") or ""),
    )
    recent = items[-window:] if window > 0 else items
    n = len(recent) or 1

    cats = Counter(
        codehub_schema.canonicalize_category(p.get("category") or p.get("pillar") or "")
        or "Uncategorized"
        for p in recent
    )
    auds = Counter(p.get("audience") or "Missing" for p in recent)
    gh_only = sum(
        1
        for p in recent
        if p.get("sources") and all("github.com" in u for u in p["sources"])
    )

    gaps: list[dict] = []
    for cat in codehub_schema.VALID_CATEGORIES:
        lo, hi = codehub_schema.TARGET_CATEGORY_SHARES[cat]
        cnt = cats.get(cat, 0)
        share = cnt / n
        status = "under" if share < lo else ("over" if share > hi else "ok")
        gaps.append(
            {
                "category": cat,
                "count": cnt,
                "share": round(share, 3),
                "target": [lo, hi],
                "delta_from_midpoint": round(share - (lo + hi) / 2, 3),
                "status": status,
            }
        )
    gaps.sort(key=lambda g: g["delta_from_midpoint"])

    aud_shares = {
        a: {"count": auds.get(a, 0), "share": round(auds.get(a, 0) / n, 3)}
        for a in sorted(codehub_schema.VALID_AUDIENCES)
    }
    recommended_audiences = sorted(
        codehub_schema.VALID_AUDIENCES, key=lambda a: auds.get(a, 0)
    )

    return {
        "window_size": len(recent),
        "total_published": len(items),
        "last_3_categories": [
            codehub_schema.canonicalize_category(p.get("category") or p.get("pillar") or "")
            for p in recent[-3:]
        ],
        "last_3_audiences": [p.get("audience") or "" for p in recent[-3:]],
        "github_only_count": gh_only,
        "github_only_share": round(gh_only / n, 3),
        "categories": gaps,
        "audiences": aud_shares,
        "recommended_next_categories": [g["category"] for g in gaps[:3]],
        "recommended_next_audiences": recommended_audiences[:2],
    }


def generate_daily_summary(
    date_str: str | None = None,
    config_path: Path = CONFIG_PATH,
    history_file: Path = HISTORY_FILE,
    state_file: Path = STATE_FILE,
    out_dir: Path = DAILY_SUMMARY_DIR,
    radar_file: Path = RADAR_FILE,
) -> Path:
    cfg = load_config(config_path)
    tz = ZoneInfo(cfg["timezone"])
    local_now = now_utc().astimezone(tz)
    target_date = date_str or local_now.strftime("%Y-%m-%d")

    history = load_history(history_file)
    state = load_state(state_file)

    day_posts = []
    for p in history.get("published", []):
        ts = parse_iso(p.get("published_at"))
        if ts and ts.astimezone(tz).strftime("%Y-%m-%d") == target_date:
            day_posts.append(p)
        elif not ts and str(p.get("slug", "")).startswith(target_date):
            day_posts.append(p)

    day_errors = []
    for e in history.get("errors", []):
        ts = parse_iso(e.get("at"))
        if ts and ts.astimezone(tz).strftime("%Y-%m-%d") == target_date:
            day_errors.append(e)

    day_rejections = []
    for r in history.get("rejected", []):
        ts = parse_iso(r.get("at"))
        if ts and ts.astimezone(tz).strftime("%Y-%m-%d") == target_date:
            day_rejections.append(r)

    categories = Counter(
        codehub_schema.canonicalize_category(p.get("category") or p.get("pillar") or "")
        or "Uncategorized"
        for p in day_posts
    )
    sources = sorted({u for p in day_posts for u in (p.get("sources") or []) if u})

    upcoming: list[str] = []
    if radar_file.exists():
        for line in radar_file.read_text(encoding="utf-8").splitlines():
            if line.startswith("### "):
                upcoming.append(line[4:].strip())

    lines = [
        f"# CodeHub Daily Operational Summary — {target_date}",
        "",
        f"- **Timezone:** `{cfg['timezone']}`",
        f"- **Generated At:** `{local_now.isoformat()}`",
        f"- **Posts Published Today:** `{len(day_posts)}`",
        f"- **Failed Executions Today:** `{len(day_errors)}`",
        f"- **Rejected Candidates Today:** `{len(day_rejections)}`",
        f"- **Consecutive Failures:** `{state.get('consecutive_failures', 0)}`",
        f"- **Next Scheduled Publish Due:** `{state.get('next_due_at') or 'ready'}`",
        "",
        "## Topics Published",
        "",
    ]
    if day_posts:
        for p in day_posts:
            cat = codehub_schema.canonicalize_category(p.get("category") or p.get("pillar") or "") or "N/A"
            lines.append(
                f"- **{p.get('title', p.get('slug'))}** (`{p.get('slug')}`) — Category: `{cat}`, Audience: `{p.get('audience') or 'N/A'}`, Message ID: `{p.get('message_id')}`"
            )
    else:
        lines.append("- None recorded for this date.")

    lines.extend(["", "## Categories Covered", ""])
    if categories:
        for cat, cnt in categories.most_common():
            lines.append(f"- **{cat}:** {cnt}")
    else:
        lines.append("- None.")

    lines.extend(["", "## Important Sources Used", ""])
    if sources:
        for u in sources:
            lines.append(f"- {u}")
    else:
        lines.append("- None.")

    lines.extend(["", "## Failed Executions & Errors", ""])
    if day_errors:
        for e in day_errors:
            lines.append(f"- `{e.get('at')}` [{e.get('stage')}] `{e.get('slug')}`: {e.get('detail')}")
    else:
        lines.append("- Zero failures.")

    lines.extend(["", "## Upcoming Opportunities (`research/topic_radar.md`)", ""])
    if upcoming:
        for item in upcoming[:5]:
            lines.append(f"- {item}")
    else:
        lines.append("- Run `topic-discovery` sweep to refresh radar.")

    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{target_date}.md"
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out_path


def telegram_health_check() -> tuple[bool, dict]:
    """Read-only Telegram Bot API health check (getMe + getChat + getChatMember). Sends ZERO messages."""
    load_dotenv()
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    state = load_state()
    if not token or not chat_id:
        return False, {
            "error": "Missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID",
            "env_file_exists": (ROOT / ".env").exists(),
            "uncertain_delivery": state.get("uncertain_delivery"),
        }

    result: dict = {
        "chat_id": chat_id,
        "uncertain_delivery": state.get("uncertain_delivery"),
        "in_progress": state.get("in_progress"),
    }
    try:
        with urllib.request.urlopen(f"https://api.telegram.org/bot{token}/getMe", timeout=15) as r:
            me = json.loads(r.read().decode("utf-8"))
        if not me.get("ok"):
            return False, {"error": f"getMe failed: {me}"}
        bot_id = me["result"].get("id")
        result["bot_username"] = me["result"].get("username")

        chat_req = urllib.request.Request(
            f"https://api.telegram.org/bot{token}/getChat",
            data=json.dumps({"chat_id": chat_id}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(chat_req, timeout=15) as r:
            chat = json.loads(r.read().decode("utf-8"))
        if not chat.get("ok"):
            return False, {"error": f"getChat failed: {chat}"}
        result["chat_title"] = chat["result"].get("title")
        result["chat_type"] = chat["result"].get("type")

        if bot_id:
            mem_req = urllib.request.Request(
                f"https://api.telegram.org/bot{token}/getChatMember",
                data=json.dumps({"chat_id": chat_id, "user_id": bot_id}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(mem_req, timeout=15) as r:
                mem = json.loads(r.read().decode("utf-8"))
            if mem.get("ok"):
                mr = mem["result"]
                result["bot_status"] = mr.get("status")
                result["can_post_messages"] = mr.get("can_post_messages", mr.get("status") in {"creator", "administrator"})
        return True, result
    except (TimeoutError, urllib.error.URLError, ValueError) as exc:
        return False, {"error": str(exc)}


def main() -> int:
    load_dotenv()
    parser = argparse.ArgumentParser(description="CodeHub Autonomous Operations CLI")
    parser.add_argument("--seed-history", action="store_true", help="Seed topic_history.json from published/ & logs/")
    parser.add_argument("--refresh-existing", action="store_true", help="Backfill canonical fields & HTML URLs on existing topic_history entries")
    parser.add_argument("--check-due", action="store_true", help="Check if a 4-hour publish run is due (exit 0 if due, 10 if cooldown/locked)")
    parser.add_argument("--force", action="store_true", help="Bypass cooldown check")
    parser.add_argument("--acquire-lock", action="store_true", help="Acquire in-progress run lock")
    parser.add_argument("--release-lock", action="store_true", help="Release in-progress lock cleanly as completed_no_publish")
    parser.add_argument("--check-duplicate", nargs=2, metavar=("SLUG", "TITLE"), help="Check duplicate against topic history")
    parser.add_argument("--sources", nargs="*", default=[], help="Source URLs for duplicate check")
    parser.add_argument("--balance", action="store_true", help="Print rolling-window editorial & audience balance report")
    parser.add_argument("--window", type=int, default=30, help="Rolling window size for --balance (0 = all posts)")
    parser.add_argument("--daily-summary", action="store_true", help="Generate today's daily operational summary")
    parser.add_argument("--date", default=None, help="Optional YYYY-MM-DD override for --daily-summary")
    parser.add_argument("--health-check", action="store_true", help="Run read-only Telegram Bot API + state health check")
    parser.add_argument("--clear-uncertain", action="store_true", help="Clear uncertain_delivery lock after manual channel verification")
    args = parser.parse_args()

    if args.seed_history:
        hist = seed_history_from_workspace(refresh_existing=args.refresh_existing)
        print(f"SEEDED: {len(hist['published'])} published posts in {HISTORY_FILE}")
        return 0

    if args.clear_uncertain:
        state = load_state()
        state["uncertain_delivery"] = None
        atomic_write_json(STATE_FILE, state)
        print("CLEARED uncertain_delivery state.")
        return 0

    if args.release_lock:
        record_run_result("completed_no_publish", detail="Lock released manually")
        print("LOCK_RELEASED.")
        return 0

    if args.check_due:
        due, msg, _ = check_due(force=args.force)
        print(msg)
        return 0 if due else 10

    if args.acquire_lock:
        state = acquire_run_lock()
        print(f"LOCK_ACQUIRED: {state['in_progress']['run_id']}")
        return 0

    if args.check_duplicate:
        slug, title = args.check_duplicate
        is_dup, reason = check_duplicate(slug, title, args.sources)
        print(reason)
        return 1 if is_dup else 0

    if args.balance:
        report = editorial_balance_report(window=args.window)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0

    if args.daily_summary:
        seed_history_from_workspace(refresh_existing=args.refresh_existing)
        out = generate_daily_summary(date_str=args.date)
        print(f"DAILY_SUMMARY: {out}")
        return 0

    if args.health_check:
        ok, info = telegram_health_check()
        print(json.dumps({"ok": ok, **info}, ensure_ascii=False))
        return 0 if ok else 1

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
