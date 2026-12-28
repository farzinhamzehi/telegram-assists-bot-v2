#!/usr/bin/env python3
"""Persistent 4-hour CodeHub autonomous scheduler daemon (restart-safe, anti-flood)."""

from __future__ import annotations

import argparse
import datetime as dt
import logging
import os
import shlex
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
import autonomous_ops  # noqa: E402

LOG_FILE = ROOT / "logs" / "scheduler_daemon.log"

DEFAULT_AGENT_PROMPT = (
    "Execute one complete CodeHub autonomous 4-hour publishing cycle following "
    ".agents/skills/autonomous-pipeline/SKILL.md and .agents/subagents/README.md. "
    "First run `python3 scripts/autonomous_ops.py --seed-history --refresh-existing && "
    "python3 scripts/autonomous_ops.py --check-due` and if skipped/locked (exit 10), exit cleanly without publishing. "
    "Otherwise run --balance, then DISCOVER -> RESEARCH -> SELECT -> WRITE -> HUMANIZE -> FORMAT RTL "
    "-> CREATE MEDIA (MANDATORY 16:9 dark-mode editorial asset or verified official screenshot) "
    "-> QUALITY CHECK (`--preflight` + `review.md` = PASS) -> PUBLISH via `publish_telegram.py --auto-publish drafts/<slug>` "
    "(every invoke_subagent call MUST use Model='Gemini Hydrogen (Medium)', never 'inherit') -> RECORD & DAILY SUMMARY -> COMMIT & PUSH changes to origin/master (never leak tokens in URLs/logs). Never publish unverified rumors, duplicates, ZWNJ hashtags, or test posts."
)

_STOP = False


def _handle_sig(signum, _frame):
    global _STOP
    _STOP = True


def setup_logging(log_path: Path) -> logging.Logger:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("codehub_daemon")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
    fh = logging.FileHandler(log_path, encoding="utf-8")
    fh.setFormatter(fmt)
    sh = logging.StreamHandler(sys.stdout)
    sh.setFormatter(fmt)
    logger.addHandler(fh)
    logger.addHandler(sh)
    return logger


def run_cycle(
    cmd: list[str],
    state_file: Path,
    config_path: Path,
    min_cooldown: int | None,
    logger: logging.Logger,
    timeout_seconds: int = 1800,
) -> str:
    due, msg, _ = autonomous_ops.check_due(
        state_file=state_file,
        config_path=config_path,
        min_cooldown_override=min_cooldown,
    )
    if not due:
        logger.info("Cycle skipped: %s", msg)
        return "skipped"

    autonomous_ops.acquire_run_lock(state_file=state_file)
    logger.info("Starting autonomous cycle: %s", " ".join(cmd[:4]))
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
        )
        if proc.returncode == 0:
            logger.info("Cycle command exited 0.")
            # Clear lock if the child command didn't already record a result — NEVER falsely record 'published'!
            st = autonomous_ops.load_state(state_file)
            if st.get("in_progress") is not None:
                autonomous_ops.record_run_result(
                    "completed_no_publish",
                    slug="daemon-cycle",
                    detail=(proc.stdout.strip()[:200] or "Child exited 0 without recording a publish"),
                    state_file=state_file,
                    config_path=config_path,
                )
            return "ok"
        err = (proc.stderr or proc.stdout).strip()[:400]
        logger.error("Cycle failed (rc=%s): %s", proc.returncode, err)
        autonomous_ops.record_run_result(
            "failed",
            detail=f"rc={proc.returncode}: {err}",
            state_file=state_file,
            config_path=config_path,
        )
        return "failed"
    except subprocess.TimeoutExpired:
        logger.error("Cycle timed out after %ss.", timeout_seconds)
        autonomous_ops.record_run_result(
            "failed",
            detail=f"Cycle command timed out after {timeout_seconds}s",
            state_file=state_file,
            config_path=config_path,
        )
        return "timeout"


def main() -> int:
    signal.signal(signal.SIGTERM, _handle_sig)
    signal.signal(signal.SIGINT, _handle_sig)

    parser = argparse.ArgumentParser(description="CodeHub 24/7 Autonomous Scheduler Daemon")
    parser.add_argument("--once", action="store_true", help="Run at most one cycle and exit")
    parser.add_argument("--max-cycles", type=int, default=0, help="Stop after N cycles (0 = run forever)")
    parser.add_argument("--interval-seconds", type=int, default=0, help="Override interval seconds from config")
    parser.add_argument("--min-cooldown-seconds", type=int, default=None, help="Override cooldown seconds")
    parser.add_argument("--state-file", type=Path, default=autonomous_ops.STATE_FILE)
    parser.add_argument("--config", type=Path, default=autonomous_ops.CONFIG_PATH)
    parser.add_argument("--log-file", type=Path, default=LOG_FILE)
    parser.add_argument("--test-cmd", default="", help="Override command string executed per cycle (for testing)")
    args = parser.parse_args()

    cfg = autonomous_ops.load_config(args.config)
    interval = args.interval_seconds or int(cfg.get("publish_interval_seconds", 14400))
    tz = ZoneInfo(cfg["timezone"])
    logger = setup_logging(args.log_file)

    if args.test_cmd:
        cmd = shlex.split(args.test_cmd)
    else:
        agy_bin = os.environ.get("AGY_BIN") or shutil.which("agy") or "/home/desktop2/.local/bin/agy"
        cmd = [agy_bin, "-p", DEFAULT_AGENT_PROMPT, "--dangerously-skip-permissions"]

    logger.info(
        "CodeHub daemon started (tz=%s, interval=%ss, state=%s)",
        tz.key,
        interval,
        args.state_file,
    )

    cycles = 0
    while not _STOP:
        run_cycle(
            cmd=cmd,
            state_file=args.state_file,
            config_path=args.config,
            min_cooldown=args.min_cooldown_seconds,
            logger=logger,
        )
        cycles += 1
        if args.once or (args.max_cycles and cycles >= args.max_cycles):
            break

        # Sleep in short increments so SIGTERM exits promptly
        deadline = time.monotonic() + interval
        while not _STOP and time.monotonic() < deadline:
            time.sleep(min(1.0, max(0.0, deadline - time.monotonic())))

    logger.info("CodeHub daemon stopped cleanly after %d cycle(s).", cycles)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
