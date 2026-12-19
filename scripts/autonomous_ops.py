#!/usr/bin/env python3
"""Persistent state, anti-flood scheduler guard, topic history, health check, and daily summary for CodeHub."""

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
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config" / "autonomous_config.json"
STATE_DIR = ROOT / "state"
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


def load_dotenv() -> None:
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


def load_config(config_path: Path = CONFIG_PATH) -> dict:
    defaults = {
        "channel_handle": "@codeeehub",
        "timezone": os.environ.get("CODEHUB_TIMEZONE", "Asia/Tehran"),
        "publish_interval_seconds": 7200,
        "min_cooldown_seconds": 6300,
        "lock_stale_seconds": 2700,
        "autonomous_publishing_enabled": True,
        "max_posts_per_run": 1,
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
        parsed = dt.datetime.fromisoformat(ts)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=dt.timezone.utc)
        return parsed.astimezone(dt.timezone.utc)
    except ValueError:
        return None


def norm_url(u: str) -> str:
    p = urlparse(u.strip())
    path = p.path.rstrip("/")
    if not path:
        return ""
    return f"{p.netloc.lower().lstrip('www.')}{path}"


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
        "schema_version": 1,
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
        },
        "recent_runs": [],
    }


def load_history(history_file: Path = HISTORY_FILE) -> dict:
    if history_file.exists():
        return json.loads(history_file.read_text(encoding="utf-8"))
    return {
        "schema_version": 1,
        "published": [],
        "rejected": [],
        "errors": [],
    }


def seed_history_from_workspace(
    history_file: Path = HISTORY_FILE,
    pub_log_file: Path = PUB_LOG_FILE,
    published_dir: Path = ROOT / "published",
) -> dict:
    """Ensure already-published CodeHub posts are present in persistent topic_history.json."""
    history = load_history(history_file)
    known_slugs = {item.get("slug") for item in history["published"]}

    log_by_slug: dict[str, dict] = {}
    if pub_log_file.exists():
        for line in pub_log_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
                if rec.get("slug"):
                    log_by_slug[rec["slug"]] = rec
            except json.JSONDecodeError:
                continue

    if published_dir.exists():
        for d in sorted(published_dir.iterdir()):
            if not d.is_dir() or d.name.startswith("_test_"):
                continue
            slug = d.name
            if slug in known_slugs:
                continue
            meta = {}
            if (d / "meta.json").exists():
                meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
            log_rec = log_by_slug.get(slug, {})
            history["published"].append(
                {
                    "slug": slug,
                    "title": meta.get("title", slug),
                    "pillar": meta.get("pillar", ""),
                    "audience": meta.get("audience", ""),
                    "sources": meta.get("sources", []),
                    "media_paths": meta.get("media_paths", []),
                    "sha256": log_rec.get("sha256", ""),
                    "message_id": log_rec.get("message_id"),
                    "published_at": log_rec.get("published_at", ""),
                }
            )
            known_slugs.add(slug)

    for slug, rec in log_by_slug.items():
        if slug not in known_slugs and not slug.startswith("_test_"):
            history["published"].append(
                {
                    "slug": slug,
                    "title": slug,
                    "pillar": "",
                    "audience": "",
                    "sources": [],
                    "media_paths": [],
                    "sha256": rec.get("sha256", ""),
                    "message_id": rec.get("message_id"),
                    "published_at": rec.get("published_at", ""),
                }
            )
            known_slugs.add(slug)

    atomic_write_json(history_file, history)
    return history


def check_duplicate(
    slug: str,
    title: str,
    sources: list[str],
    sha256: str = "",
    history_file: Path = HISTORY_FILE,
    threshold: float = 0.55,
) -> tuple[bool, str]:
    """Return (is_duplicate, reason)."""
    history = load_history(history_file)
    cand_urls = {n for u in sources if (n := norm_url(u))}

    for item in history.get("published", []):
        if slug and item.get("slug") == slug:
            return True, f"Duplicate slug already published: {slug}"
        if sha256 and item.get("sha256") and item.get("sha256") == sha256:
            return True, f"Duplicate content SHA-256 already published ({item.get('slug')})"
        prev_urls = {n for u in item.get("sources", []) if (n := norm_url(u))}
        overlap = cand_urls & prev_urls
        if overlap:
            return True, f"Duplicate canonical source URL already published in {item.get('slug')}: {sorted(overlap)[0]}"
        if title and item.get("title"):
            sim = title_similarity(title, item["title"])
            if sim >= threshold:
                return True, f"High title similarity ({sim:.2f}) with published post {item.get('slug')}: {item.get('title')}"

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
        else int(cfg.get("min_cooldown_seconds", 6300))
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
) -> dict:
    cfg = load_config(config_path)
    state = load_state(state_file)
    now = now_utc()
    interval = int(cfg.get("publish_interval_seconds", 7200))

    state["in_progress"] = None
    state["last_run_completed_at"] = now.isoformat()

    if status == "published":
        state["last_publish_at"] = now.isoformat()
        state["last_published_slug"] = slug
        state["last_message_id"] = message_id
        state["next_due_at"] = (now + dt.timedelta(seconds=interval)).isoformat()
        state["consecutive_failures"] = 0
        state["uncertain_delivery"] = None
        state["totals"]["published"] = int(state["totals"].get("published", 0)) + 1
    elif status == "uncertain_timeout":
        state["uncertain_delivery"] = {
            "slug": slug,
            "at": now.isoformat(),
            "detail": detail,
        }
        state["consecutive_failures"] = int(state.get("consecutive_failures", 0)) + 1
        state["totals"]["failed"] = int(state["totals"].get("failed", 0)) + 1
    elif status == "skipped_cooldown":
        state["totals"]["skipped_cooldown"] = int(state["totals"].get("skipped_cooldown", 0)) + 1
    elif status == "duplicate_blocked":
        state["totals"]["duplicates_blocked"] = int(state["totals"].get("duplicates_blocked", 0)) + 1
    elif status == "quality_failed":
        state["totals"]["quality_failures"] = int(state["totals"].get("quality_failures", 0)) + 1
        state["consecutive_failures"] = int(state.get("consecutive_failures", 0)) + 1
    else:
        state["consecutive_failures"] = int(state.get("consecutive_failures", 0)) + 1
        state["totals"]["failed"] = int(state["totals"].get("failed", 0)) + 1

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
            "category": category,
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


def generate_daily_summary(
    date_str: str | None = None,
    config_path: Path = CONFIG_PATH,
    history_file: Path = HISTORY_FILE,
    state_file: Path = STATE_FILE,
    out_dir: Path = DAILY_SUMMARY_DIR,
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

    categories = Counter(p.get("pillar") or "Uncategorized" for p in day_posts)
    sources = sorted({u for p in day_posts for u in p.get("sources", []) if u})

    upcoming: list[str] = []
    if RADAR_FILE.exists():
        for line in RADAR_FILE.read_text(encoding="utf-8").splitlines():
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
            lines.append(
                f"- **{p.get('title', p.get('slug'))}** (`{p.get('slug')}`) — Category: `{p.get('pillar') or 'N/A'}`, Audience: `{p.get('audience') or 'N/A'}`, Message ID: `{p.get('message_id')}`"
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
    """Read-only Telegram Bot API health check (getMe + getChat). Sends ZERO messages."""
    load_dotenv()
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat_id:
        return False, {"error": "Missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID"}

    result: dict = {"chat_id": chat_id}
    try:
        with urllib.request.urlopen(f"https://api.telegram.org/bot{token}/getMe", timeout=15) as r:
            me = json.loads(r.read().decode("utf-8"))
        if not me.get("ok"):
            return False, {"error": f"getMe failed: {me}"}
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
        return True, result
    except (TimeoutError, urllib.error.URLError, ValueError) as exc:
        return False, {"error": str(exc)}


def main() -> int:
    load_dotenv()
    parser = argparse.ArgumentParser(description="CodeHub Autonomous Operations CLI")
    parser.add_argument("--seed-history", action="store_true", help="Seed topic_history.json from published/ & logs/")
    parser.add_argument("--check-due", action="store_true", help="Check if a 2-hour publish run is due (exit 0 if due, 10 if cooldown/locked)")
    parser.add_argument("--force", action="store_true", help="Bypass cooldown check")
    parser.add_argument("--acquire-lock", action="store_true", help="Acquire in-progress run lock")
    parser.add_argument("--check-duplicate", nargs=2, metavar=("SLUG", "TITLE"), help="Check duplicate against topic history")
    parser.add_argument("--sources", nargs="*", default=[], help="Source URLs for duplicate check")
    parser.add_argument("--daily-summary", action="store_true", help="Generate today's daily operational summary")
    parser.add_argument("--health-check", action="store_true", help="Run read-only Telegram Bot API + state health check")
    parser.add_argument("--clear-uncertain", action="store_true", help="Clear uncertain_delivery lock after manual channel verification")
    args = parser.parse_args()

    if args.seed_history:
        hist = seed_history_from_workspace()
        print(f"SEEDED: {len(hist['published'])} published posts in {HISTORY_FILE}")
        return 0

    if args.clear_uncertain:
        state = load_state()
        state["uncertain_delivery"] = None
        atomic_write_json(STATE_FILE, state)
        print("CLEARED uncertain_delivery state.")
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

    if args.daily_summary:
        seed_history_from_workspace()
        out = generate_daily_summary()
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
