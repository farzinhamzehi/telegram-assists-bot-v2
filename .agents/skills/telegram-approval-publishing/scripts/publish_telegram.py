#!/usr/bin/env python3
"""Safe, approval-locked Telegram Bot API publisher for CodeHub."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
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


def strip_html_for_length(text: str) -> str:
    """Approximate Telegram's rendered character count for HTML parse_mode."""
    no_tags = re.sub(r"<[^>]+>", "", text)
    return html.unescape(no_tags)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def compute_manifest_hash(
    chat_id: str, parse_mode: str, text: str, media_paths: list[Path]
) -> str:
    payload = {
        "chat_id": chat_id,
        "parse_mode": parse_mode,
        "text": text,
        "media": [
            {"path": str(p.relative_to(ROOT)), "sha256": sha256_file(p)}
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
            p = cand_local if cand_local.exists() else cand_root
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


def prepare_approval(draft_dir: Path, chat_id: str, skip_style_lint: bool = False) -> Path:
    meta_path = draft_dir / "meta.json"
    post_path = draft_dir / "post.html"
    if not meta_path.exists() or not post_path.exists():
        raise FileNotFoundError("Draft must contain meta.json and post.html")

    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    text = post_path.read_text(encoding="utf-8")
    rtl_issues = run_rtl_check(text)
    if rtl_issues:
        joined = "; ".join(rtl_issues)
        raise ValueError(
            f"Draft failed Persian RTL check (run persian-rtl-formatting first): {joined}"
        )
    if not skip_style_lint:
        lint_issues = run_human_writing_lint(text)
        if lint_issues:
            joined = "; ".join(lint_issues)
            raise ValueError(
                f"Draft failed human-writing style lint (run human-writing first): {joined}"
            )
    parse_mode = meta.get("parse_mode", "HTML")
    media_paths = resolve_media_paths(meta, draft_dir)

    rendered_len = len(strip_html_for_length(text))
    limit = 1024 if media_paths else 4096
    if rendered_len > limit:
        raise ValueError(
            f"Rendered text length ({rendered_len}) exceeds Telegram limit ({limit})."
        )

    slug = meta.get("slug") or draft_dir.name
    target_dir = APPROVED_DIR / slug
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(post_path, target_dir / "post.html")
    shutil.copy2(meta_path, target_dir / "meta.json")
    if (draft_dir / "review.md").exists():
        shutil.copy2(draft_dir / "review.md", target_dir / "review.md")

    digest = compute_manifest_hash(chat_id, parse_mode, text, media_paths)
    manifest = {
        "slug": slug,
        "title": meta.get("title", slug),
        "pillar": meta.get("pillar", ""),
        "audience": meta.get("audience", ""),
        "chat_id": chat_id,
        "parse_mode": parse_mode,
        "intended_action": meta.get(
            "intended_action", "sendPhoto" if len(media_paths) == 1 else "sendMessage"
        ),
        "rendered_length": rendered_len,
        "media_paths": [str(p.relative_to(ROOT)) for p in media_paths],
        "sha256": digest,
        "prepared_at": dt.datetime.now(dt.timezone.utc).isoformat(),
    }
    (target_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    approval_stub = {
        "approved": False,
        "approved_by": "",
        "approved_at": "",
        "approval_statement": "",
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

    if not approval.get("approved") is True:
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

    rendered_len = len(strip_html_for_length(text))
    limit = 1024 if media_paths else 4096
    if rendered_len > limit:
        raise ValueError(
            f"Rendered text length ({rendered_len}) exceeds Telegram limit ({limit})."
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
        ctype = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="{field_name}"; filename="{path.name}"\r\nContent-Type: {ctype}\r\n\r\n'.encode(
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
    except (TimeoutError, urllib.error.URLError) as exc:
        raise RuntimeError(
            f"Network/timeout error ({exc}). DO NOT blindly retry: verify in channel whether the post was delivered."
        ) from exc


def validate_html_tags(raw_html: str) -> list[str]:
    """Basic balanced-tag check for Telegram HTML subset."""
    issues: list[str] = []
    allowed = {"b", "strong", "i", "em", "u", "ins", "s", "strike", "del", "code", "pre", "a", "blockquote"}
    stack: list[str] = []
    for m in re.finditer(r"<(/?)([a-zA-Z0-9]+)(?:\s[^>]*)?>", raw_html):
        closing, tag = m.group(1) == "/", m.group(2).lower()
        if tag not in allowed:
            issues.append(f"Unsupported Telegram HTML tag: <{tag}>")
            continue
        if not closing:
            stack.append(tag)
        else:
            if not stack or stack[-1] != tag:
                issues.append(f"Mismatched closing tag </{tag}>")
            else:
                stack.pop()
    if stack:
        issues.append(f"Unclosed HTML tag(s): {stack}")
    return issues


def check_review_pass(draft_dir: Path) -> None:
    review_path = draft_dir / "review.md"
    if not review_path.exists():
        raise ValueError("Autonomous publish blocked: missing review.md (run quality-review first).")
    content = review_path.read_text(encoding="utf-8")
    if re.search(r"\*\*Status:\*\*\s*`?FAIL`?", content, re.I):
        raise ValueError("Autonomous publish blocked: review.md status is FAIL.")
    if not re.search(r"\*\*Status:\*\*\s*`?PASS`?", content, re.I):
        raise ValueError("Autonomous publish blocked: review.md does not explicitly record Status: PASS.")


def build_telegram_payload(chat_id: str, parse_mode: str, text: str, media_paths: list[Path]) -> tuple[str, dict, list[tuple[str, Path]]]:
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
        is_video = ext in {".mp4", ".mov", ".m4v"}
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
        mtype = "video" if p.suffix.lower() in {".mp4", ".mov", ".m4v"} else "photo"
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


def auto_publish(
    draft_dir: Path,
    chat_id: str,
    token: str,
    dry_run: bool = False,
    api_base: str = DEFAULT_API_BASE,
    timeout: int = 30,
    state_file: Path = autonomous_ops.STATE_FILE,
    history_file: Path = autonomous_ops.HISTORY_FILE,
    published_dir: Path = PUBLISHED_DIR,
    pub_log_file: Path = LOGS_FILE,
    config_path: Path = autonomous_ops.CONFIG_PATH,
    force_cooldown: bool = False,
) -> int:
    """Validate quality gate, duplicate guard, and cooldown, then publish & archive autonomously."""
    cfg = autonomous_ops.load_config(config_path)
    if not cfg.get("autonomous_publishing_enabled", False):
        raise PermissionError("Autonomous publishing is disabled in config/autonomous_config.json.")

    meta_path = draft_dir / "meta.json"
    post_path = draft_dir / "post.html"
    if not meta_path.exists() or not post_path.exists():
        raise FileNotFoundError("Draft must contain meta.json and post.html")

    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    slug = meta.get("slug") or draft_dir.name
    title = meta.get("title", slug)
    sources = meta.get("sources", [])

    # Never allow test slugs to hit the real Telegram API / production channel
    if slug.startswith("_test_") and api_base == DEFAULT_API_BASE and not dry_run:
        raise PermissionError(f"Blocked test slug {slug!r} from publishing to production Telegram API.")

    # Cooldown & uncertain-delivery guard
    due, due_msg, _ = autonomous_ops.check_due(
        state_file=state_file, config_path=config_path, force=force_cooldown
    )
    if not due:
        if due_msg.startswith("SKIPPED_COOLDOWN"):
            autonomous_ops.record_run_result("skipped_cooldown", slug=slug, detail=due_msg, state_file=state_file, config_path=config_path)
        raise PermissionError(due_msg)

    # Full quality gate
    text = post_path.read_text(encoding="utf-8")
    parse_mode = meta.get("parse_mode", "HTML")
    media_paths = resolve_media_paths(meta, draft_dir)

    try:
        check_review_pass(draft_dir)
        if cfg.get("require_media", True) and not media_paths:
            raise ValueError(
                "Media required: config/autonomous_config.json requires at least one verified image/media file in media_paths."
            )
        html_issues = validate_html_tags(text)
        if html_issues:
            raise ValueError(f"HTML validation failed: {'; '.join(html_issues)}")
        rtl_issues = run_rtl_check(text)
        if rtl_issues:
            raise ValueError(f"RTL validation failed: {'; '.join(rtl_issues)}")
        lint_issues = run_human_writing_lint(text)
        if lint_issues:
            raise ValueError(f"Human-writing lint failed: {'; '.join(lint_issues)}")
        rendered_len = len(strip_html_for_length(text))
        tg_limit = 1024 if media_paths else 4096
        if rendered_len > tg_limit:
            raise ValueError(f"Rendered text length ({rendered_len}) exceeds Telegram limit ({tg_limit}).")
        editorial_cap = int(
            cfg.get("max_rendered_chars_with_code", 900)
            if "<pre>" in text
            else cfg.get("max_rendered_chars", 750)
        )
        if rendered_len > editorial_cap:
            raise ValueError(
                f"Rendered text length ({rendered_len}) exceeds CodeHub short-post cap ({editorial_cap} chars). Shorten to 350–650 chars."
            )
    except ValueError as err:
        autonomous_ops.record_error("quality_gate", str(err), slug=slug, history_file=history_file)
        autonomous_ops.record_run_result("quality_failed", slug=slug, detail=str(err), state_file=state_file, config_path=config_path)
        raise

    digest = compute_manifest_hash(chat_id, parse_mode, text, media_paths)

    # Duplicate prevention against persistent topic history
    is_dup, dup_reason = autonomous_ops.check_duplicate(
        slug=slug,
        title=title,
        sources=sources,
        sha256=digest,
        history_file=history_file,
        threshold=float(cfg.get("duplicate_title_jaccard_threshold", 0.55)),
    )
    if is_dup:
        autonomous_ops.record_rejection(title, meta.get("pillar", ""), dup_reason, history_file=history_file)
        autonomous_ops.record_run_result("duplicate_blocked", slug=slug, detail=dup_reason, state_file=state_file, config_path=config_path)
        raise PermissionError(f"Duplicate blocked: {dup_reason}")

    method, fields, files = build_telegram_payload(chat_id, parse_mode, text, media_paths)

    if dry_run:
        print(f"AUTO_DRY_RUN OK: slug={slug}, method={method}, chat_id={chat_id}, rendered_len={rendered_len}, sha256={digest}")
        return 0

    try:
        resp = post_telegram(token, method, fields, files, api_base=api_base, timeout=timeout)
    except RuntimeError as exc:
        autonomous_ops.record_error("telegram_timeout", str(exc), slug=slug, history_file=history_file)
        autonomous_ops.record_run_result("uncertain_timeout", slug=slug, detail=str(exc), state_file=state_file, config_path=config_path)
        raise

    if not resp.get("ok"):
        err_msg = f"Telegram API error: {resp}"
        autonomous_ops.record_error("telegram_api", err_msg, slug=slug, history_file=history_file)
        autonomous_ops.record_run_result("failed", slug=slug, detail=err_msg, state_file=state_file, config_path=config_path)
        print(err_msg, file=sys.stderr)
        return 1

    result = resp["result"]
    msg_id = result[0]["message_id"] if isinstance(result, list) else result["message_id"]
    now_iso = dt.datetime.now(dt.timezone.utc).isoformat()

    # Archive complete package to published/<slug>/
    target_dir = published_dir / slug
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(post_path, target_dir / "post.html")
    shutil.copy2(meta_path, target_dir / "meta.json")
    if (draft_dir / "review.md").exists():
        shutil.copy2(draft_dir / "review.md", target_dir / "review.md")

    manifest = {
        "slug": slug,
        "title": title,
        "pillar": meta.get("pillar", ""),
        "audience": meta.get("audience", ""),
        "chat_id": chat_id,
        "parse_mode": parse_mode,
        "intended_action": method,
        "rendered_length": rendered_len,
        "media_paths": [str(p.relative_to(ROOT)) for p in media_paths],
        "sha256": digest,
        "prepared_at": now_iso,
        "mode": "autonomous",
    }
    (target_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    approval = {
        "approved": True,
        "approved_by": "autonomous-policy",
        "approved_at": now_iso,
        "approval_statement": "Autonomous 24/7 publishing authorized by channel owner",
        "sha256": digest,
    }
    (target_dir / "approval.json").write_text(json.dumps(approval, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Append to publication history JSONL
    pub_log_file.parent.mkdir(parents=True, exist_ok=True)
    with pub_log_file.open("a", encoding="utf-8") as f:
        f.write(
            json.dumps(
                {
                    "slug": slug,
                    "chat_id": chat_id,
                    "method": method,
                    "message_id": msg_id,
                    "sha256": digest,
                    "mode": "autonomous",
                    "published_at": now_iso,
                },
                ensure_ascii=False,
            )
            + "\n"
        )

    # Update persistent topic history & scheduler state
    history = autonomous_ops.load_history(history_file)
    history["published"].append(
        {
            "slug": slug,
            "title": title,
            "pillar": meta.get("pillar", ""),
            "audience": meta.get("audience", ""),
            "sources": sources,
            "media_paths": manifest["media_paths"],
            "sha256": digest,
            "message_id": msg_id,
            "published_at": now_iso,
        }
    )
    autonomous_ops.atomic_write_json(history_file, history)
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
    LOGS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with LOGS_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def load_dotenv() -> None:
    """Load key=value pairs from ROOT/.env without overriding existing env vars."""
    env_file = ROOT / ".env"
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
    parser.add_argument("--dry-run", action="store_true", help="Verify everything without calling Telegram API")
    parser.add_argument("--skip-style-lint", action="store_true", help="Bypass automated human-writing style lint on prepare")
    parser.add_argument("--api-base", default=DEFAULT_API_BASE, help="Override Telegram Bot API base URL (for safe local testing)")
    parser.add_argument("--force-cooldown", action="store_true", help="Bypass 2-hour cooldown guard on --auto-publish")
    args = parser.parse_args()

    if not args.prepare_approval and not args.publish and not args.auto_publish:
        parser.error("Specify --prepare-approval <draft_dir>, --publish <approved_dir>, or --auto-publish <draft_dir>")

    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()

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
            force_cooldown=args.force_cooldown,
        )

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

    manifest, text, media_paths = verify_approval(args.publish.resolve(), chat_id)

    if len(media_paths) == 0:
        method = "sendMessage"
        fields = {
            "chat_id": chat_id,
            "text": text,
            "parse_mode": manifest["parse_mode"],
            "link_preview_options": {"is_disabled": True},
        }
        files = []
    elif len(media_paths) == 1:
        ext = media_paths[0].suffix.lower()
        is_video = ext in {".mp4", ".mov", ".m4v"}
        method = "sendVideo" if is_video else "sendPhoto"
        field_key = "video" if is_video else "photo"
        fields = {"chat_id": chat_id, "caption": text, "parse_mode": manifest["parse_mode"]}
        files = [(field_key, media_paths[0])]
    else:
        method = "sendMediaGroup"
        media_items = []
        files = []
        for i, p in enumerate(media_paths):
            attach = f"file{i}"
            mtype = "video" if p.suffix.lower() in {".mp4", ".mov", ".m4v"} else "photo"
            item = {"type": mtype, "media": f"attach://{attach}"}
            if i == 0:
                item["caption"] = text
                item["parse_mode"] = manifest["parse_mode"]
            media_items.append(item)
            files.append((attach, p))
        fields = {"chat_id": chat_id, "media": json.dumps(media_items, ensure_ascii=False)}

    if args.dry_run:
        print(f"DRY_RUN OK: method={method}, chat_id={chat_id}, sha256={manifest['sha256']}")
        return 0

    resp = post_telegram(token, method, fields, files)
    if not resp.get("ok"):
        print(f"Telegram API error: {resp}", file=sys.stderr)
        return 1

    result = resp["result"]
    msg_id = result[0]["message_id"] if isinstance(result, list) else result["message_id"]
    log_publication(
        {
            "slug": manifest["slug"],
            "chat_id": chat_id,
            "method": method,
            "message_id": msg_id,
            "sha256": manifest["sha256"],
            "published_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        }
    )
    print(f"Published successfully: message_id={msg_id}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (FileNotFoundError, PermissionError, ValueError, RuntimeError) as err:
        print(f"ERROR: {err}", file=sys.stderr)
        raise SystemExit(1)
