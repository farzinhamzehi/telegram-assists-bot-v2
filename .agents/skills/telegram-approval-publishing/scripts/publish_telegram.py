#!/usr/bin/env python3
"""Safe, approval-locked Telegram Bot API publisher for CodeHub."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import importlib.util
import json
import mimetypes
import os
import re
import shutil
import sys
import urllib.error
import urllib.request
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
APPROVED_DIR = ROOT / "approved"
PUBLISHED_DIR = ROOT / "published"
LOGS_FILE = ROOT / "logs" / "publication_history.jsonl"
DEFAULT_API_BASE = "https://api.telegram.org"

if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
import autonomous_ops  # noqa: E402
import codehub_schema  # noqa: E402

NON_APPROVAL_PHRASES = {
    "looks good",
    "looks good.",
    "continue",
    "continue.",
    "fix this",
    "fix this.",
    "prepare the next one",
    "prepare the next one.",
    "nice draft",
    "خوبه",
    "ادامه بده",
}

ALLOWED_HTML_TAGS = {
    "b", "strong", "i", "em", "u", "ins", "s", "strike", "del",
    "code", "pre", "a", "blockquote", "tg-spoiler",
}


def strip_html_for_length(text: str) -> str:
    """Return rendered plain text as Telegram counts it (tags stripped, HTML entities unescaped)."""
    return codehub_schema.strip_html_for_length(text)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _safe_rel_path(p: Path) -> str:
    resolved = p.resolve()
    try:
        return str(resolved.relative_to(ROOT.resolve()))
    except ValueError:
        return str(resolved)


def compute_manifest_hash(
    chat_id: str, parse_mode: str, text: str, media_paths: list[Path]
) -> str:
    payload = {
        "chat_id": chat_id,
        "parse_mode": parse_mode,
        "text": text,
        "media": [
            {"path": _safe_rel_path(p), "sha256": sha256_file(p.resolve())}
            for p in media_paths
        ],
    }
    encoded = json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def resolve_media_paths(meta: dict, base_dir: Path) -> list[Path]:
    paths: list[Path] = []
    for raw in meta.get("media_paths", []):
        p = Path(raw)
        if not p.is_absolute():
            cand_root = ROOT / p
            cand_local = base_dir / p
            p = cand_root if cand_root.exists() else cand_local
        if not p.exists():
            raise FileNotFoundError(f"Media file not found: {raw}")
        paths.append(p.resolve())
    return paths


def run_human_writing_lint(text: str) -> list[str]:
    linter_path = (
        ROOT / ".agents" / "skills" / "human-writing" / "scripts" / "lint_human_writing.py"
    )
    if not linter_path.exists():
        return []
    spec = importlib.util.spec_from_file_location("lint_human_writing", linter_path)
    if spec is None or spec.loader is None:
        return []
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.lint_text(text)


def run_rtl_check(text: str) -> list[str]:
    rtl_path = (
        ROOT / ".agents" / "skills" / "persian-rtl-formatting" / "scripts" / "rtl_format_check.py"
    )
    if not rtl_path.exists():
        return []
    spec = importlib.util.spec_from_file_location("rtl_format_check", rtl_path)
    if spec is None or spec.loader is None:
        return []
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.validate_rtl(text)


def validate_html_tags(raw_html: str) -> list[str]:
    """Balanced-tag, allowed-tag, unescaped-angle-bracket, and attribute check for Telegram HTML."""
    issues: list[str] = []
    stack: list[str] = []
    tag_re = re.compile(r"<(/?)([a-zA-Z0-9-]+)(\s[^>]*)?>")
    last_end = 0
    for m in tag_re.finditer(raw_html):
        # Check stray '<' or '>' in plain text between tags
        gap = raw_html[last_end : m.start()]
        if "<" in gap or ">" in gap:
            issues.append(f"Unescaped '<' or '>' in text near: {gap.strip()[:40]!r}")
        last_end = m.end()

        closing = m.group(1) == "/"
        tag = m.group(2).lower()
        attrs = m.group(3) or ""
        if tag not in ALLOWED_HTML_TAGS:
            issues.append(f"Unsupported Telegram HTML tag: <{tag}>")
            continue
        if not closing:
            if tag == "a":
                hm = re.search(r'href\s*=\s*(["\'])([^"\']+)\1', attrs)
                if not hm:
                    issues.append("Anchor tag <a> is missing a valid quoted href attribute.")
                else:
                    href_val = hm.group(2)
                    if "&" in href_val and not re.fullmatch(r"(?:[^&]|&(?:amp|lt|gt|quot);)*", href_val):
                        issues.append(f"Unescaped '&' in href attribute (use '&amp;'): {href_val!r}")
            stack.append(tag)
        else:
            if not stack or stack[-1] != tag:
                issues.append(f"Mismatched closing tag </{tag}>")
            else:
                stack.pop()
    tail = raw_html[last_end:]
    if "<" in tail or ">" in tail:
        issues.append(f"Unescaped '<' or '>' in text near: {tail.strip()[:40]!r}")
    if stack:
        issues.append(f"Unclosed HTML tag(s): {stack}")
    return issues


def check_review_pass(draft_dir: Path) -> list[str]:
    """Validate review.md exists and explicitly records PASS (never FAIL)."""
    review_path = draft_dir / "review.md"
    if not review_path.exists():
        return ["Autonomous publish blocked: missing review.md (run quality-review first)."]
    content = review_path.read_text(encoding="utf-8")
    if re.search(r"(?:^|\n)\s*(?:[-*]\s*)?\*{0,2}Status:?\*{0,2}\s*`?FAIL`?\b", content, re.I):
        return ["Autonomous publish blocked: review.md status is FAIL."]
    if not re.search(r"(?:^|\n)\s*(?:[-*]\s*)?\*{0,2}Status:?\*{0,2}\s*`?PASS`?\b", content, re.I):
        return ["Autonomous publish blocked: review.md does not explicitly record Status: PASS."]
    return []


def build_telegram_payload(
    chat_id: str, parse_mode: str, text: str, media_paths: list[Path]
) -> tuple[str, dict, list[tuple[str, Path]]]:
    if len(media_paths) == 0:
        return (
            "sendMessage",
            {
                "chat_id": chat_id,
                "text": text,
                "parse_mode": parse_mode,
                "link_preview_options": {"is_disabled": True},
            },
            [],
        )
    if len(media_paths) == 1:
        ext = media_paths[0].suffix.lower()
        is_video = ext in codehub_schema.ALLOWED_SEND_VIDEO_EXTS
        method = "sendVideo" if is_video else "sendPhoto"
        field_key = "video" if is_video else "photo"
        return (
            method,
            {"chat_id": chat_id, "caption": text, "parse_mode": parse_mode},
            [(field_key, media_paths[0])],
        )
    media_items = []
    files = []
    for i, p in enumerate(media_paths):
        attach = f"file{i}"
        mtype = "video" if p.suffix.lower() in codehub_schema.ALLOWED_SEND_VIDEO_EXTS else "photo"
        item = {"type": mtype, "media": f"attach://{attach}"}
        if i == 0:
            item["caption"] = text
            item["parse_mode"] = parse_mode
        media_items.append(item)
        files.append((attach, p))
    return (
        "sendMediaGroup",
        {"chat_id": chat_id, "media": json.dumps(media_items, ensure_ascii=False)},
        files,
    )


def run_quality_gate(
    draft_dir: Path,
    meta: dict,
    text: str,
    media_paths: list[Path],
    cfg: dict,
    *,
    require_review: bool = True,
    strict_editorial: bool = True,
) -> tuple[list[str], dict]:
    """Run every automated editorial, schema, HTML, RTL, URL, hashtag, length, and media gate.

    Returns (issues, metrics) collecting ALL failures in a single pass instead of failing on the first.
    """
    issues: list[str] = []
    slug = str(meta.get("slug") or draft_dir.name).strip()

    if require_review:
        issues.extend(check_review_pass(draft_dir))

    # Media presence & integrity
    require_media = bool(cfg.get("require_media", True))
    if require_media and not media_paths:
        issues.append(
            "Media required: config/autonomous_config.json requires at least one verified image/media file in media_paths."
        )
    for mp in media_paths:
        issues.extend(codehub_schema.validate_media_file(mp))

    # Canonical meta.json validation
    if strict_editorial:
        issues.extend(
            codehub_schema.validate_meta(
                meta,
                root=ROOT,
                slug=slug,
                post_html=text,
                require_media=False,  # already checked above
                require_research_notes=bool(cfg.get("require_research_notes", True)),
                max_story_age_days=int(cfg.get("max_story_age_days", 10)),
            )
        )

    # Check intended_action aligns with actual send method
    if media_paths:
        if len(media_paths) == 1:
            expected_method = (
                "sendVideo"
                if media_paths[0].suffix.lower() in codehub_schema.ALLOWED_SEND_VIDEO_EXTS
                else "sendPhoto"
            )
        else:
            expected_method = "sendMediaGroup"
    else:
        expected_method = "sendMessage"
    intended = str(meta.get("intended_action") or "").strip()
    if intended and intended != expected_method:
        issues.append(
            f"meta.json intended_action={intended!r} does not match payload method={expected_method!r}."
        )

    # HTML balance & unescaped chars
    html_issues = validate_html_tags(text)
    if html_issues:
        issues.extend(f"HTML validation failed: {x}" for x in html_issues)

    # RTL & BiDi
    rtl_issues = run_rtl_check(text)
    if rtl_issues:
        issues.extend(f"RTL validation failed: {x}" for x in rtl_issues)

    # Human-writing lint
    lint_issues = run_human_writing_lint(text)
    if lint_issues:
        issues.extend(f"Human-writing lint failed: {x}" for x in lint_issues)

    # Footer signature
    if strict_editorial and codehub_schema.FOOTER_EXACT not in text:
        issues.append(f"Missing exact CodeHub footer signature: {codehub_schema.FOOTER_EXACT}")

    # Source line & URL hygiene
    html_urls = codehub_schema.extract_urls_from_html(text)
    if strict_editorial:
        if not html_urls:
            issues.append("Post body is missing direct canonical source link(s).")
        if "منابع:" not in text and "منبع:" not in text:
            issues.append("Missing Persian source line label ('منبع:' or 'منابع:').")
        for u in html_urls:
            issues.extend(codehub_schema.validate_url_quality(u))

    # Hashtags (count 3-5, unique, no ZWNJ checked by RTL validator too)
    tags = codehub_schema.extract_hashtags(text)
    if strict_editorial:
        if len(tags) < 3 or len(tags) > 5:
            issues.append(f"Hashtag count ({len(tags)}) must be between 3 and 5: {tags}")
        if len(tags) != len(set(tags)):
            issues.append(f"Duplicate hashtag detected: {tags}")

    # Length limits (both Unicode codepoints and Telegram UTF-16 code units)
    rendered_len, utf16_len, _ = codehub_schema.render_length(text)
    tg_limit = 1024 if media_paths else 4096
    if utf16_len > tg_limit or rendered_len > tg_limit:
        issues.append(
            f"Rendered text length (chars={rendered_len}, utf16={utf16_len}) exceeds Telegram limit ({tg_limit})."
        )
    has_code_block = bool(re.search(r"<pre\b", text, re.IGNORECASE))
    editorial_cap = int(
        cfg.get("max_rendered_chars_with_code", 900)
        if has_code_block
        else cfg.get("max_rendered_chars", 750)
    )
    if rendered_len > editorial_cap:
        issues.append(
            f"Rendered text length ({rendered_len}) exceeds CodeHub short-post cap ({editorial_cap} chars). Shorten to 350–650 chars."
        )

    metrics = {
        "slug": slug,
        "method": expected_method,
        "rendered_chars": rendered_len,
        "rendered_utf16": utf16_len,
        "has_code_block": has_code_block,
        "editorial_cap": editorial_cap,
        "hashtag_count": len(tags),
        "source_count": len(html_urls),
        "media_count": len(media_paths),
    }
    return issues, metrics


def prepare_approval(draft_dir: Path, chat_id: str, skip_style_lint: bool = False) -> Path:
    meta_path = draft_dir / "meta.json"
    post_path = draft_dir / "post.html"
    if not meta_path.exists() or not post_path.exists():
        raise FileNotFoundError("Draft must contain meta.json and post.html")

    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    text = post_path.read_text(encoding="utf-8")
    media_paths = resolve_media_paths(meta, draft_dir)
    cfg = autonomous_ops.load_config()

    html_issues = validate_html_tags(text)
    if html_issues:
        raise ValueError(f"Draft failed HTML validation: {'; '.join(html_issues)}")
    rtl_issues = run_rtl_check(text)
    if rtl_issues:
        raise ValueError(
            f"Draft failed Persian RTL check (run persian-rtl-formatting first): {'; '.join(rtl_issues)}"
        )
    if not skip_style_lint:
        lint_issues = run_human_writing_lint(text)
        if lint_issues:
            raise ValueError(
                f"Draft failed human-writing style lint (run human-writing first): {'; '.join(lint_issues)}"
            )
    for mp in media_paths:
        m_issues = codehub_schema.validate_media_file(mp)
        if m_issues:
            raise ValueError(f"Draft media validation failed: {'; '.join(m_issues)}")

    rendered_len, utf16_len, _ = codehub_schema.render_length(text)
    limit = 1024 if media_paths else 4096
    if utf16_len > limit or rendered_len > limit:
        raise ValueError(
            f"Rendered text length (chars={rendered_len}, utf16={utf16_len}) exceeds Telegram limit ({limit})."
        )
    if not cfg.get("skip_editorial_cap_on_manual"):
        has_pre = bool(re.search(r"<pre\b", text, re.IGNORECASE))
        cap = int(cfg.get("max_rendered_chars_with_code", 900) if has_pre else cfg.get("max_rendered_chars", 750))
        if rendered_len > cap:
            raise ValueError(f"Rendered text length ({rendered_len}) exceeds CodeHub short-post cap ({cap}).")

    parse_mode = meta.get("parse_mode", "HTML")
    canon = codehub_schema.canonicalize_meta(meta, slug=draft_dir.name, post_html=text)
    slug = canon["slug"]
    target_dir = APPROVED_DIR / slug
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(post_path, target_dir / "post.html")
    shutil.copy2(meta_path, target_dir / "meta.json")
    if (draft_dir / "review.md").exists():
        shutil.copy2(draft_dir / "review.md", target_dir / "review.md")

    digest = compute_manifest_hash(chat_id, parse_mode, text, media_paths)
    manifest = {
        "slug": slug,
        "title": canon["title"],
        "category": canon["category"],
        "pillar": canon["category"],
        "audience": canon["audience"],
        "chat_id": chat_id,
        "parse_mode": parse_mode,
        "intended_action": canon["intended_action"] or ("sendPhoto" if len(media_paths) == 1 else "sendMessage"),
        "rendered_length": rendered_len,
        "rendered_utf16": utf16_len,
        "media_paths": [_safe_rel_path(p) for p in media_paths],
        "sha256": digest,
        "prepared_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "mode": "manual",
    }
    (target_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    approval_stub = {
        "approved": False,
        "approved_by": "",
        "approved_at": "",
        "approval_statement": "",
        "mode": "manual",
        "sha256": digest,
    }
    (target_dir / "approval.json").write_text(
        json.dumps(approval_stub, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"Prepared approval package at {target_dir} (sha256={digest})")
    return target_dir


def verify_approval(approved_dir: Path, chat_id: str) -> tuple[dict, str, list[Path]]:
    manifest_path = approved_dir / "manifest.json"
    approval_path = approved_dir / "approval.json"
    post_path = approved_dir / "post.html"
    if not (manifest_path.exists() and approval_path.exists() and post_path.exists()):
        raise FileNotFoundError(
            "Approved directory must contain manifest.json, approval.json, and post.html"
        )

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    approval = json.loads(approval_path.read_text(encoding="utf-8"))
    text = post_path.read_text(encoding="utf-8")
    media_paths = resolve_media_paths(manifest, approved_dir)

    if approval.get("approved") is not True:
        raise PermissionError("Publication blocked: approval.json 'approved' is not true.")

    stmt = str(approval.get("approval_statement", "")).strip().lower()
    if not stmt or stmt in NON_APPROVAL_PHRASES:
        raise PermissionError(
            "Publication blocked: explicit approval statement is missing or invalid."
        )
    if not approval.get("approved_by") or not approval.get("approved_at"):
        raise PermissionError(
            "Publication blocked: 'approved_by' and 'approved_at' are required."
        )

    expected_chat = manifest.get("chat_id")
    if expected_chat != chat_id:
        raise PermissionError(
            f"Destination mismatch: manifest={expected_chat!r}, target={chat_id!r}."
        )

    live_hash = compute_manifest_hash(
        chat_id, manifest.get("parse_mode", "HTML"), text, media_paths
    )
    if live_hash != manifest.get("sha256") or live_hash != approval.get("sha256"):
        raise PermissionError(
            "Publication blocked: content or media changed after approval (SHA-256 mismatch)."
        )

    html_issues = validate_html_tags(text)
    if html_issues:
        raise ValueError(f"HTML validation failed: {'; '.join(html_issues)}")

    rendered_len, utf16_len, _ = codehub_schema.render_length(text)
    limit = 1024 if media_paths else 4096
    if utf16_len > limit or rendered_len > limit:
        raise ValueError(
            f"Rendered text length (chars={rendered_len}, utf16={utf16_len}) exceeds Telegram limit ({limit})."
        )

    return manifest, text, media_paths


def build_multipart(fields: dict[str, str], files: list[tuple[str, Path]]) -> tuple[bytes, str]:
    boundary = uuid.uuid4().hex
    parts: list[bytes] = []
    for name, val in fields.items():
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{val}\r\n'.encode(
                "utf-8"
            )
        )
    for field_name, path in files:
        safe_name = path.name.replace('"', "_")
        ctype = mimetypes.guess_type(safe_name)[0] or "application/octet-stream"
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="{field_name}"; filename="{safe_name}"\r\nContent-Type: {ctype}\r\n\r\n'.encode(
                "utf-8"
            )
        )
        parts.append(path.read_bytes())
        parts.append(b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode("utf-8"))
    return b"".join(parts), boundary


def post_telegram(
    token: str,
    method: str,
    fields: dict[str, str],
    files: list[tuple[str, Path]],
    api_base: str = DEFAULT_API_BASE,
    timeout: int = 30,
) -> dict:
    url = f"{api_base.rstrip('/')}/bot{token}/{method}"
    if files:
        body, boundary = build_multipart(fields, files)
        headers = {"Content-Type": f"multipart/form-data; boundary={boundary}"}
    else:
        body = json.dumps(fields, ensure_ascii=False).encode("utf-8")
        headers = {"Content-Type": "application/json"}

    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        # Definite HTTP response from Telegram (e.g. 400 Bad Request, 403 Forbidden, 429 Too Many Requests).
        # HTTPError is a subclass of URLError — handle it FIRST so deterministic rejections never lock
        # the scheduler as 'uncertain_timeout'!
        raw_body = ""
        try:
            raw_body = exc.read().decode("utf-8", errors="replace")
            parsed = json.loads(raw_body)
            if isinstance(parsed, dict) and "ok" in parsed:
                return parsed
        except (ValueError, OSError):
            pass
        if exc.code >= 500:
            raise RuntimeError(
                f"Telegram server HTTP {exc.code} without JSON confirmation ({raw_body[:200]}). DO NOT blindly retry: verify channel delivery."
            ) from exc
        return {"ok": False, "error_code": exc.code, "description": raw_body[:300] or str(exc)}
    except (TimeoutError, urllib.error.URLError) as exc:
        raise RuntimeError(
            f"Network/timeout error ({exc}). DO NOT blindly retry: verify in channel whether the post was delivered."
        ) from exc


def _append_publication_log_unique(pub_log_file: Path, entry: dict) -> None:
    """Append entry to JSONL publication log, refusing duplicate slug entries."""
    pub_log_file.parent.mkdir(parents=True, exist_ok=True)
    if pub_log_file.exists():
        for line in pub_log_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
                if rec.get("slug") == entry.get("slug"):
                    return
            except json.JSONDecodeError:
                continue
    with pub_log_file.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def _record_published_history(history_file: Path, record: dict) -> None:
    history = autonomous_ops.load_history(history_file)
    slug = record.get("slug")
    if any(item.get("slug") == slug for item in history.get("published", [])):
        return
    history["published"].append(record)
    autonomous_ops.atomic_write_json(history_file, history)


def _archive_package(
    *,
    source_dir: Path,
    published_dir: Path,
    slug: str,
    manifest: dict,
    approval: dict,
) -> Path:
    target_dir = published_dir / slug
    target_dir.mkdir(parents=True, exist_ok=True)
    for name in ("post.html", "meta.json", "review.md"):
        src = source_dir / name
        if src.exists():
            shutil.copy2(src, target_dir / name)
    (target_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (target_dir / "approval.json").write_text(
        json.dumps(approval, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return target_dir


def auto_publish(
    draft_dir: Path,
    chat_id: str,
    token: str,
    dry_run: bool = False,
    preflight_only: bool = False,
    api_base: str = DEFAULT_API_BASE,
    timeout: int | None = None,
    state_file: Path = autonomous_ops.STATE_FILE,
    history_file: Path = autonomous_ops.HISTORY_FILE,
    published_dir: Path = PUBLISHED_DIR,
    pub_log_file: Path = LOGS_FILE,
    config_path: Path = autonomous_ops.CONFIG_PATH,
    force_cooldown: bool = False,
) -> int:
    """Validate quality gate, duplicate guard, and cooldown, then publish & archive autonomously."""
    cfg = autonomous_ops.load_config(config_path)
    if not cfg.get("autonomous_publishing_enabled", False) and not preflight_only:
        raise PermissionError("Autonomous publishing is disabled in config/autonomous_config.json.")

    meta_path = draft_dir / "meta.json"
    post_path = draft_dir / "post.html"
    if not meta_path.exists() or not post_path.exists():
        raise FileNotFoundError("Draft must contain meta.json and post.html")

    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    text = post_path.read_text(encoding="utf-8")
    canon = codehub_schema.canonicalize_meta(meta, slug=draft_dir.name, post_html=text)
    slug = canon["slug"]
    title = canon["title"]
    sources = canon["sources"]
    parse_mode = canon["parse_mode"]

    # Never allow test slugs to hit the real Telegram API / production channel
    if slug.startswith("_test_") and api_base == DEFAULT_API_BASE and not dry_run and not preflight_only:
        raise PermissionError(f"Blocked test slug {slug!r} from publishing to production Telegram API.")

    # Cooldown & uncertain-delivery guard (do NOT clear active lock on skipped_cooldown!)
    if not preflight_only:
        due, due_msg, _ = autonomous_ops.check_due(
            state_file=state_file, config_path=config_path, force=force_cooldown
        )
        if not due:
            if due_msg.startswith("SKIPPED_COOLDOWN"):
                autonomous_ops.record_run_result(
                    "skipped_cooldown",
                    slug=slug,
                    detail=due_msg,
                    state_file=state_file,
                    config_path=config_path,
                    clear_lock=False,
                )
            raise PermissionError(due_msg)

    media_paths = resolve_media_paths(meta, draft_dir)
    gate_issues, metrics = run_quality_gate(
        draft_dir,
        meta,
        text,
        media_paths,
        cfg,
        require_review=not preflight_only,
        strict_editorial=True,
    )

    digest = compute_manifest_hash(chat_id, parse_mode, text, media_paths)
    is_dup, dup_reason = autonomous_ops.check_duplicate(
        slug=slug,
        title=title,
        sources=sources,
        sha256=digest,
        history_file=history_file,
        threshold=float(cfg.get("duplicate_title_jaccard_threshold", 0.55)),
        extra_text=codehub_schema.strip_html_for_length(text),
    )

    if preflight_only:
        report = {
            "ok": not gate_issues and not is_dup,
            "slug": slug,
            "metrics": metrics,
            "duplicate": is_dup,
            "duplicate_reason": dup_reason if is_dup else "",
            "issues": gate_issues,
            "sha256": digest,
        }
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ok"] else 1

    if gate_issues:
        joined = " | ".join(gate_issues)
        autonomous_ops.record_error("quality_gate", joined, slug=slug, history_file=history_file)
        autonomous_ops.record_run_result(
            "quality_failed", slug=slug, detail=joined, state_file=state_file, config_path=config_path
        )
        raise ValueError(joined)

    if is_dup:
        autonomous_ops.record_rejection(title, canon["category"], dup_reason, history_file=history_file)
        autonomous_ops.record_run_result(
            "duplicate_blocked", slug=slug, detail=dup_reason, state_file=state_file, config_path=config_path
        )
        raise PermissionError(f"Duplicate blocked: {dup_reason}")

    method, fields, files = build_telegram_payload(chat_id, parse_mode, text, media_paths)

    if dry_run:
        print(
            f"AUTO_DRY_RUN OK: slug={slug}, method={method}, chat_id={chat_id}, "
            f"rendered_len={metrics['rendered_chars']}, utf16={metrics['rendered_utf16']}, sha256={digest}"
        )
        return 0

    effective_timeout = (
        timeout
        if timeout is not None
        else (180 if any(p.suffix.lower() in codehub_schema.ALLOWED_SEND_VIDEO_EXTS for _, p in files) else 30)
    )
    try:
        resp = post_telegram(token, method, fields, files, api_base=api_base, timeout=effective_timeout)
    except RuntimeError as exc:
        autonomous_ops.record_error("telegram_timeout", str(exc), slug=slug, history_file=history_file)
        autonomous_ops.record_run_result(
            "uncertain_timeout", slug=slug, detail=str(exc), state_file=state_file, config_path=config_path
        )
        raise

    if not resp.get("ok"):
        err_msg = f"Telegram API error: {resp}"
        autonomous_ops.record_error("telegram_api", err_msg, slug=slug, history_file=history_file)
        autonomous_ops.record_run_result(
            "failed", slug=slug, detail=err_msg, state_file=state_file, config_path=config_path
        )
        print(err_msg, file=sys.stderr)
        return 1

    result = resp["result"]
    msg_id = result[0]["message_id"] if isinstance(result, list) else result["message_id"]
    now_iso = dt.datetime.now(dt.timezone.utc).isoformat()

    manifest = {
        "slug": slug,
        "title": title,
        "category": canon["category"],
        "pillar": canon["category"],
        "audience": canon["audience"],
        "credibility_status": canon["credibility_status"],
        "chat_id": chat_id,
        "parse_mode": parse_mode,
        "intended_action": method,
        "rendered_length": metrics["rendered_chars"],
        "rendered_utf16": metrics["rendered_utf16"],
        "media_paths": [_safe_rel_path(p) for p in media_paths],
        "sha256": digest,
        "prepared_at": now_iso,
        "mode": "autonomous",
    }
    approval = {
        "approved": True,
        "approved_by": "autonomous-policy",
        "approved_at": now_iso,
        "approval_statement": "Autonomous 24/7 publishing authorized by channel owner",
        "mode": "autonomous",
        "sha256": digest,
    }
    _archive_package(
        source_dir=draft_dir,
        published_dir=published_dir,
        slug=slug,
        manifest=manifest,
        approval=approval,
    )

    _append_publication_log_unique(
        pub_log_file,
        {
            "slug": slug,
            "chat_id": chat_id,
            "method": method,
            "message_id": msg_id,
            "sha256": digest,
            "mode": "autonomous",
            "published_at": now_iso,
        },
    )
    _record_published_history(
        history_file,
        {
            "slug": slug,
            "title": title,
            "category": canon["category"],
            "pillar": canon["category"],
            "audience": canon["audience"],
            "credibility_status": canon["credibility_status"],
            "sources": sources,
            "cve_ids": canon["cve_ids"],
            "media_paths": manifest["media_paths"],
            "event_date": canon["event_date"],
            "publication_date": canon["publication_date"],
            "sha256": digest,
            "message_id": msg_id,
            "published_at": now_iso,
        },
    )
    autonomous_ops.record_run_result(
        "published",
        slug=slug,
        message_id=msg_id,
        detail=f"Published via {method}",
        state_file=state_file,
        config_path=config_path,
    )
    if history_file == autonomous_ops.HISTORY_FILE:
        autonomous_ops.generate_daily_summary()

    print(f"Published autonomously: slug={slug}, message_id={msg_id}")
    return 0


def log_publication(entry: dict) -> None:
    _append_publication_log_unique(LOGS_FILE, entry)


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


def main() -> int:
    load_dotenv()
    parser = argparse.ArgumentParser(description="CodeHub Telegram Publisher")
    parser.add_argument("--prepare-approval", type=Path, help="Draft directory to lock")
    parser.add_argument("--publish", type=Path, help="Approved directory to publish")
    parser.add_argument("--auto-publish", type=Path, help="Draft directory to validate and publish autonomously")
    parser.add_argument("--preflight", type=Path, help="Run all quality/schema/URL/hashtag/media/duplicate checks without mutating state")
    parser.add_argument("--dry-run", action="store_true", help="Verify everything without calling Telegram API")
    parser.add_argument("--skip-style-lint", action="store_true", help="Bypass automated human-writing style lint on prepare")
    parser.add_argument("--api-base", default=DEFAULT_API_BASE, help="Override Telegram Bot API base URL (for safe local testing)")
    parser.add_argument("--timeout", type=int, default=None, help="HTTP timeout in seconds (defaults to 180 for video uploads, 30 otherwise)")
    parser.add_argument("--force-cooldown", action="store_true", help="Bypass 1-hour cooldown guard on --auto-publish")
    args = parser.parse_args()

    if not args.prepare_approval and not args.publish and not args.auto_publish and not args.preflight:
        parser.error("Specify --preflight, --prepare-approval, --publish, or --auto-publish <dir>")

    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()

    if args.preflight:
        return auto_publish(
            args.preflight.resolve(),
            chat_id=chat_id or "@codeeehub",
            token="PREFLIGHT",
            dry_run=True,
            preflight_only=True,
        )

    if args.prepare_approval:
        target_chat = chat_id or "@codeeehub"
        prepare_approval(args.prepare_approval.resolve(), target_chat, skip_style_lint=args.skip_style_lint)
        return 0

    if args.auto_publish:
        if not args.dry_run:
            token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
            if not token or not chat_id:
                print(
                    "ERROR: Missing Telegram configuration. Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID.",
                    file=sys.stderr,
                )
                return 2
        else:
            token = "DRY_RUN"
            chat_id = chat_id or "@codeeehub"
        return auto_publish(
            args.auto_publish.resolve(),
            chat_id=chat_id,
            token=token,
            dry_run=args.dry_run,
            api_base=args.api_base,
            timeout=args.timeout,
            force_cooldown=args.force_cooldown,
        )

    # Manual --publish path (now protected with test-slug guard, dedupe, archive, history, and timeout safety)
    if not args.dry_run:
        token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
        if not token or not chat_id:
            print(
                "ERROR: Missing Telegram configuration. Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID.",
                file=sys.stderr,
            )
            return 2
    else:
        token = "DRY_RUN"
        if not chat_id:
            manifest_preview = json.loads((args.publish / "manifest.json").read_text(encoding="utf-8"))
            chat_id = manifest_preview.get("chat_id", "@codeeehub")

    approved_dir = args.publish.resolve()
    manifest, text, media_paths = verify_approval(approved_dir, chat_id)
    slug = manifest["slug"]

    if slug.startswith("_test_") and args.api_base == DEFAULT_API_BASE and not args.dry_run:
        raise PermissionError(f"Blocked test slug {slug!r} from publishing to production Telegram API.")

    meta_raw = json.loads((approved_dir / "meta.json").read_text(encoding="utf-8")) if (approved_dir / "meta.json").exists() else {}
    canon = codehub_schema.canonicalize_meta(meta_raw, slug=slug, post_html=text)
    is_dup, dup_reason = autonomous_ops.check_duplicate(
        slug=slug,
        title=manifest.get("title", slug),
        sources=canon["sources"],
        sha256=manifest["sha256"],
        extra_text=strip_html_for_length(text),
    )
    if is_dup:
        raise PermissionError(f"Duplicate blocked on manual --publish: {dup_reason}")

    method, fields, files = build_telegram_payload(chat_id, manifest["parse_mode"], text, media_paths)

    if args.dry_run:
        print(f"DRY_RUN OK: method={method}, chat_id={chat_id}, sha256={manifest['sha256']}")
        return 0

    effective_timeout = (
        args.timeout
        if args.timeout is not None
        else (180 if any(p.suffix.lower() in codehub_schema.ALLOWED_SEND_VIDEO_EXTS for _, p in files) else 30)
    )
    try:
        resp = post_telegram(token, method, fields, files, api_base=args.api_base, timeout=effective_timeout)
    except RuntimeError as exc:
        autonomous_ops.record_error("telegram_timeout", str(exc), slug=slug)
        autonomous_ops.record_run_result("uncertain_timeout", slug=slug, detail=str(exc))
        raise

    if not resp.get("ok"):
        print(f"Telegram API error: {resp}", file=sys.stderr)
        return 1

    result = resp["result"]
    msg_id = result[0]["message_id"] if isinstance(result, list) else result["message_id"]
    now_iso = dt.datetime.now(dt.timezone.utc).isoformat()
    approval = json.loads((approved_dir / "approval.json").read_text(encoding="utf-8"))
    _archive_package(
        source_dir=approved_dir,
        published_dir=PUBLISHED_DIR,
        slug=slug,
        manifest=manifest,
        approval=approval,
    )
    log_publication(
        {
            "slug": slug,
            "chat_id": chat_id,
            "method": method,
            "message_id": msg_id,
            "sha256": manifest["sha256"],
            "mode": "manual",
            "published_at": now_iso,
        }
    )
    _record_published_history(
        autonomous_ops.HISTORY_FILE,
        {
            "slug": slug,
            "title": canon["title"],
            "category": canon["category"],
            "pillar": canon["category"],
            "audience": canon["audience"],
            "credibility_status": canon["credibility_status"],
            "sources": canon["sources"],
            "cve_ids": canon["cve_ids"],
            "media_paths": manifest.get("media_paths", []),
            "event_date": canon["event_date"],
            "publication_date": canon["publication_date"],
            "sha256": manifest["sha256"],
            "message_id": msg_id,
            "published_at": now_iso,
        },
    )
    autonomous_ops.record_run_result("published", slug=slug, message_id=msg_id, detail=f"Published manually via {method}")
    autonomous_ops.generate_daily_summary()
    print(f"Published successfully: message_id={msg_id}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (FileNotFoundError, PermissionError, ValueError, RuntimeError) as err:
        print(f"ERROR: {err}", file=sys.stderr)
        raise SystemExit(1)
