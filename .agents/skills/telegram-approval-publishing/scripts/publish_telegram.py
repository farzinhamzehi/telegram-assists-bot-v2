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
LOGS_FILE = ROOT / "logs" / "publication_history.jsonl"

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


def post_telegram(token: str, method: str, fields: dict[str, str], files: list[tuple[str, Path]]) -> dict:
    url = f"https://api.telegram.org/bot{token}/{method}"
    if files:
        body, boundary = build_multipart(fields, files)
        headers = {"Content-Type": f"multipart/form-data; boundary={boundary}"}
    else:
        body = json.dumps(fields, ensure_ascii=False).encode("utf-8")
        headers = {"Content-Type": "application/json"}

    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (TimeoutError, urllib.error.URLError) as exc:
        raise RuntimeError(
            f"Network/timeout error ({exc}). DO NOT blindly retry: verify in channel whether the post was delivered."
        ) from exc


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
    parser.add_argument("--dry-run", action="store_true", help="Verify everything without calling Telegram API")
    parser.add_argument("--skip-style-lint", action="store_true", help="Bypass automated human-writing style lint on prepare")
    args = parser.parse_args()

    if not args.prepare_approval and not args.publish:
        parser.error("Specify --prepare-approval <draft_dir> or --publish <approved_dir>")

    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()

    if args.prepare_approval:
        target_chat = chat_id or "@codeeehub"
        prepare_approval(args.prepare_approval.resolve(), target_chat, skip_style_lint=args.skip_style_lint)
        return 0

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
