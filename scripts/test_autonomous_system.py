#!/usr/bin/env python3
"""Comprehensive end-to-end test suite for CodeHub's 24/7 autonomous publishing system.

Runs all tests in isolated temp directories and against a local mock Telegram Bot API
HTTP server. Sends ZERO messages to the real @codeeehub channel.
"""

from __future__ import annotations

import datetime as dt
import http.server
import importlib.util
import json
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import autonomous_ops  # noqa: E402

PUB_SCRIPT = ROOT / ".agents" / "skills" / "telegram-approval-publishing" / "scripts" / "publish_telegram.py"
spec = importlib.util.spec_from_file_location("publish_telegram", PUB_SCRIPT)
pub = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pub)


class MockTelegramHandler(http.server.BaseHTTPRequestHandler):
    mode = "ok"
    received: list[dict] = []
    next_msg_id = 9001

    def log_message(self, format, *args):  # silence stderr noise
        pass

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length)
        if MockTelegramHandler.mode == "timeout":
            time.sleep(2.5)
            return
        if MockTelegramHandler.mode == "api_error":
            payload = {"ok": False, "error_code": 400, "description": "Bad Request: simulated"}
            raw = json.dumps(payload).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return

        msg_id = MockTelegramHandler.next_msg_id
        MockTelegramHandler.next_msg_id += 1
        MockTelegramHandler.received.append(
            {
                "path": self.path,
                "content_type": self.headers.get("Content-Type", ""),
                "body_len": len(body),
                "message_id": msg_id,
            }
        )
        payload = {"ok": True, "result": {"message_id": msg_id}}
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)


def start_mock_server():
    httpd = socketserver.TCPServer(("127.0.0.1", 0), MockTelegramHandler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, f"http://127.0.0.1:{port}"


def make_valid_draft(base: Path, slug: str, title: str, url: str, media_paths: list[str] | None = None) -> Path:
    d = base / slug
    d.mkdir(parents=True, exist_ok=True)
    meta = {
        "slug": slug,
        "title": title,
        "pillar": "Software Development & Programming",
        "template": "06-technology-news.md",
        "audience": "Intermediate",
        "credibility_status": "Confirmed",
        "parse_mode": "HTML",
        "intended_action": "sendPhoto" if media_paths else "sendMessage",
        "media_paths": media_paths or [],
        "sources": [url],
    }
    post_html = (
        f"تیم مهندسی <b>Next.js</b> نسخه جدید فریم‌ورک رو با بهبودهای عملکردی و امنیتی منتشر کرده.\n\n"
        f"این آپدیت تمرکز مستقیمی روی پایداری رندر سمت سرور و کاهش مصرف حافظه در سرویس‌های پروداکشن داره.\n\n"
        f"منبع: <a href=\"{url}\">Official Release</a>\n\n"
        f"#برنامه‌نویسی #خبر #Nextjs\n"
        f"🔴 <a href=\"https://t.me/codeeehub\">&lt;CodeHub/&gt;</a>"
    )
    review_md = "# Quality Review\n\n- **Status:** `PASS`\n"
    (d / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    (d / "post.html").write_text(post_html, encoding="utf-8")
    (d / "review.md").write_text(review_md, encoding="utf-8")
    return d


def run_tests() -> int:
    results: list[tuple[str, bool, str]] = []
    httpd, api_base = start_mock_server()
    tmp_root = Path(tempfile.mkdtemp(prefix="codehub_test_"))

    try:
        # 1. Scheduler shortened-interval test (2 cycles at 2s interval)
        sched_state = tmp_root / "sched_state.json"
        sched_log = tmp_root / "sched.log"
        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "codehub_daemon.py"),
                "--max-cycles",
                "2",
                "--interval-seconds",
                "2",
                "--min-cooldown-seconds",
                "1",
                "--state-file",
                str(sched_state),
                "--log-file",
                str(sched_log),
                "--test-cmd",
                f"{sys.executable} -c \"print('mock-cycle-ok')\"",
            ],
            capture_output=True,
            text=True,
            timeout=20,
        )
        st = autonomous_ops.load_state(sched_state)
        ok1 = proc.returncode == 0 and st["totals"]["published"] == 2
        results.append(("1. Scheduler shortened-interval execution (2 cycles)", ok1, f"rc={proc.returncode}, published={st['totals']['published']}"))

        # 2. Restart & missed-run anti-flood recovery + stale lock recovery
        rec_state = tmp_root / "recovery_state.json"
        ten_hours_ago = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=10)).isoformat()
        autonomous_ops.atomic_write_json(
            rec_state,
            {
                "schema_version": 1,
                "last_publish_at": ten_hours_ago,
                "in_progress": {"run_id": "crashed", "pid": 999999, "started_at": ten_hours_ago},
                "uncertain_delivery": None,
                "consecutive_failures": 0,
                "totals": {"runs": 1, "published": 1, "failed": 0, "skipped_cooldown": 0, "duplicates_blocked": 0, "quality_failures": 0},
                "recent_runs": [],
            },
        )
        due_after_outage, msg_a, _ = autonomous_ops.check_due(state_file=rec_state)
        autonomous_ops.record_run_result("published", slug="post-after-outage", message_id=9000, state_file=rec_state)
        due_immediately, msg_b, _ = autonomous_ops.check_due(state_file=rec_state)
        ok2 = due_after_outage is True and due_immediately is False and "SKIPPED_COOLDOWN" in msg_b
        results.append(("2. Restart, stale-lock & anti-flood recovery", ok2, f"after_outage={due_after_outage}, immediate_second={due_immediately} ({msg_b})"))

        # 3. Safe mock Telegram publishing (text-only sendMessage + media sendPhoto)
        pub_state = tmp_root / "pub_state.json"
        pub_hist = tmp_root / "pub_history.json"
        pub_dir = tmp_root / "published"
        pub_log = tmp_root / "pub_log.jsonl"
        drafts_dir = tmp_root / "drafts"

        MockTelegramHandler.mode = "ok"
        MockTelegramHandler.received.clear()

        d1 = make_valid_draft(drafts_dir, "2026-12-19_mock-text-post", "Mock Text Tech Release 2026", "https://example.com/blog/release-1")
        rc_text = pub.auto_publish(
            d1,
            chat_id="@test_mock_channel",
            token="MOCK_TOKEN",
            api_base=api_base,
            state_file=pub_state,
            history_file=pub_hist,
            published_dir=pub_dir,
            pub_log_file=pub_log,
        )
        ok3a = rc_text == 0 and (pub_dir / "2026-12-19_mock-text-post" / "manifest.json").exists() and len(MockTelegramHandler.received) == 1
        results.append(("3. Safe mock Telegram sendMessage + archival", ok3a, f"rc={rc_text}, mock_calls={len(MockTelegramHandler.received)}"))

        # 4. Media attachment test (sendPhoto multipart with real workspace logo)
        d_media = make_valid_draft(
            drafts_dir,
            "2026-12-19_mock-photo-post",
            "Mock Visual Architecture Diagram Update",
            "https://example.com/blog/visual-2",
            media_paths=["media/source/codehub-logo.jpg"],
        )
        rc_photo = pub.auto_publish(
            d_media,
            chat_id="@test_mock_channel",
            token="MOCK_TOKEN",
            api_base=api_base,
            state_file=pub_state,
            history_file=pub_hist,
            published_dir=pub_dir,
            pub_log_file=pub_log,
            force_cooldown=True,
        )
        ok4 = rc_photo == 0 and MockTelegramHandler.received[-1]["path"].endswith("/sendPhoto") and "multipart/form-data" in MockTelegramHandler.received[-1]["content_type"]
        results.append(("4. Media production attachment (sendPhoto multipart)", ok4, f"rc={rc_photo}, endpoint={MockTelegramHandler.received[-1]['path']}"))

        # 5. Duplicate prevention (same slug, same URL, similar title)
        dup_slug, _ = autonomous_ops.check_duplicate("2026-12-19_mock-text-post", "Unrelated", ["https://example.com/x"], history_file=pub_hist)
        dup_url, _ = autonomous_ops.check_duplicate("2026-12-19_new-slug", "Unrelated", ["https://example.com/blog/release-1"], history_file=pub_hist)
        dup_title, _ = autonomous_ops.check_duplicate("2026-12-19_new-slug2", "Mock Text Tech Release 2026 Announced", ["https://example.com/y"], history_file=pub_hist)
        ok5 = dup_slug and dup_url and dup_title
        results.append(("5. Duplicate prevention (slug, URL, title similarity)", ok5, f"slug={dup_slug}, url={dup_url}, title={dup_title}"))

        # 6. Persian human-writing + RTL quality gate rejection
        d_bad = make_valid_draft(drafts_dir, "2026-12-19_bad-rtl-ai", "Bad Draft Test", "https://example.com/bad")
        (d_bad / "post.html").write_text("OpenAI در دنیای امروز یک مدل جدید داد.\n#خبر\n🔴 <a href=\"https://t.me/codeeehub\">&lt;CodeHub/&gt;</a>", encoding="utf-8")
        bad_blocked = False
        try:
            pub.auto_publish(
                d_bad,
                chat_id="@test_mock_channel",
                token="MOCK_TOKEN",
                api_base=api_base,
                state_file=pub_state,
                history_file=pub_hist,
                published_dir=pub_dir,
                pub_log_file=pub_log,
                force_cooldown=True,
            )
        except ValueError as e:
            bad_blocked = "RTL" in str(e) or "Human-writing" in str(e)
        results.append(("6. Quality gate blocks bad RTL/AI-cliché draft", bad_blocked, f"blocked={bad_blocked}"))

        # 7. Test-slug production safety guard (never publishes _test_* to real API)
        d_test_slug = make_valid_draft(drafts_dir, "_test_never_prod", "Test Never Prod", "https://example.com/test-prod")
        prod_blocked = False
        try:
            pub.auto_publish(
                d_test_slug,
                chat_id="@codeeehub",
                token="FAKE",
                api_base=pub.DEFAULT_API_BASE,
                state_file=pub_state,
                history_file=pub_hist,
                published_dir=pub_dir,
                pub_log_file=pub_log,
                force_cooldown=True,
            )
        except PermissionError as e:
            prod_blocked = "Blocked test slug" in str(e)
        results.append(("7. Production safety guard blocks _test_* slugs", prod_blocked, f"blocked={prod_blocked}"))

        # 8. Timeout & uncertain-delivery recovery (blocks blind retry!)
        MockTelegramHandler.mode = "timeout"
        d_timeout = make_valid_draft(drafts_dir, "2026-12-19_timeout-test", "Timeout Recovery Test Story", "https://example.com/timeout-story")
        timeout_caught = False
        try:
            pub.auto_publish(
                d_timeout,
                chat_id="@test_mock_channel",
                token="MOCK_TOKEN",
                api_base=api_base,
                timeout=1,
                state_file=pub_state,
                history_file=pub_hist,
                published_dir=pub_dir,
                pub_log_file=pub_log,
                force_cooldown=True,
            )
        except RuntimeError:
            timeout_caught = True
        due_after_timeout, timeout_msg, _ = autonomous_ops.check_due(state_file=pub_state, force=True)
        ok8 = timeout_caught and (due_after_timeout is False) and ("uncertain timeout" in timeout_msg.lower())
        results.append(("8. Timeout safety records uncertain state & blocks retry", ok8, f"caught={timeout_caught}, retry_blocked={not due_after_timeout}"))

        # 9. Topic discovery & credibility filtering (rank_topics.py)
        rank_proc = subprocess.run(
            [sys.executable, str(ROOT / ".agents" / "skills" / "topic-discovery" / "scripts" / "rank_topics.py"), "--input", str(ROOT / "research" / "topic_candidates.json")],
            capture_output=True,
            text=True,
        )
        ok9 = rank_proc.returncode == 0 and "PASS:" in rank_proc.stdout
        results.append(("9. Topic discovery, dedupe & credibility ranking", ok9, rank_proc.stdout.strip()))

        # 10. Live read-only Telegram Bot API health check (getMe + getChat, ZERO posts sent)
        hc_ok, hc_info = autonomous_ops.telegram_health_check()
        results.append(("10. Live read-only Telegram Bot API health check", hc_ok, json.dumps(hc_info, ensure_ascii=False)))

        # 11. Workspace validation & daily summary generation
        val_proc = subprocess.run([sys.executable, str(ROOT / "scripts" / "validate_workspace.py")], capture_output=True, text=True)
        summary_path = autonomous_ops.generate_daily_summary(history_file=pub_hist, state_file=pub_state, out_dir=tmp_root / "summaries")
        ok11 = val_proc.returncode == 0 and summary_path.exists()
        results.append(("11. Workspace validator & daily summary generator", ok11, f"{val_proc.stdout.strip()} | summary={summary_path.name}"))

    finally:
        httpd.shutdown()
        shutil.rmtree(tmp_root, ignore_errors=True)

    failed = 0
    for name, passed, detail in results:
        tag = "PASS" if passed else "FAIL"
        if not passed:
            failed += 1
        print(f"[{tag}] {name} — {detail}")

    print(f"\nTOTAL: {len(results) - failed}/{len(results)} passed.")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(run_tests())
