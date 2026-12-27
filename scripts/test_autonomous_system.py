#!/usr/bin/env python3
"""Comprehensive end-to-end & regression test suite for CodeHub's autonomous publishing system.

Runs all tests in isolated temp directories and against a local mock Telegram Bot API
HTTP server. Sends ZERO messages to @codeeehub and leaves ZERO side effects in production files.
Pass --live to also run the read-only Telegram Bot API health check (getMe/getChat).
"""

from __future__ import annotations

import argparse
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
import codehub_daemon  # noqa: E402
import codehub_schema  # noqa: E402


def _load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


pub = _load("publish_telegram", ".agents/skills/telegram-approval-publishing/scripts/publish_telegram.py")
rtl = _load("rtl_format_check", ".agents/skills/persian-rtl-formatting/scripts/rtl_format_check.py")
hw = _load("lint_human_writing", ".agents/skills/human-writing/scripts/lint_human_writing.py")
rank = _load("rank_topics", ".agents/skills/topic-discovery/scripts/rank_topics.py")


class MockTelegramHandler(http.server.BaseHTTPRequestHandler):
    mode = "ok"
    received: list[dict] = []
    next_msg_id = 9001

    def log_message(self, format, *args):
        pass

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length)
        if MockTelegramHandler.mode == "timeout":
            time.sleep(2.5)
            return
        if MockTelegramHandler.mode == "http_400":
            payload = {"ok": False, "error_code": 400, "description": "Bad Request: entity parse error"}
            raw = json.dumps(payload).encode("utf-8")
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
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


def make_valid_draft(
    base: Path,
    slug: str,
    title: str,
    url: str,
    *,
    media_paths: list[str] | None = None,
    research_rel: str = "research/2026-12-27_japan-frontia-noetra-budget.md",
) -> Path:
    d = base / slug
    d.mkdir(parents=True, exist_ok=True)
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    meta = {
        "slug": slug,
        "title": title,
        "category": "Software Development & Programming",
        "template": "06-technology-news.md",
        "audience": "Intermediate",
        "credibility_status": "Confirmed",
        "event_date": today,
        "publication_date": today,
        "research_notes": research_rel,
        "parse_mode": "HTML",
        "media_paths": (resolved_media := (media_paths if media_paths is not None else ["media/source/codehub-logo.jpg"])),
        "intended_action": "sendPhoto" if resolved_media else "sendMessage",
        "sources": [url],
        "created_at": dt.datetime.now(dt.timezone.utc).isoformat(),
    }
    post_html = (
        f"تیم مهندسی <b>Next.js</b> نسخه جدید فریم‌ورک رو با بهبودهای عملکردی و امنیتی منتشر کرده.\n\n"
        f"این آپدیت تمرکز مستقیمی روی پایداری رندر سمت سرور و کاهش مصرف حافظه در سرویس‌های پروداکشن داره.\n\n"
        f"منبع: <a href=\"{url}\">Official Release</a>\n\n"
        f"#برنامه_نویسی #خبر #Nextjs\n"
        f"🔴 <a href=\"https://t.me/codeeehub\">&lt;CodeHub/&gt;</a>"
    )
    review_md = "# Quality Review\n\n- **Status:** `PASS`\n"
    (d / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    (d / "post.html").write_text(post_html, encoding="utf-8")
    (d / "review.md").write_text(review_md, encoding="utf-8")
    return d


def run_tests(live: bool = False) -> int:
    results: list[tuple[str, bool, str]] = []
    httpd, api_base = start_mock_server()
    tmp_root = Path(tempfile.mkdtemp(prefix="codehub_test_"))

    try:
        # 1. Scheduler non-publish exit 0 MUST record completed_no_publish (NOT published!)
        sched_state = tmp_root / "sched_state.json"
        sched_log = tmp_root / "sched.log"
        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "codehub_daemon.py"),
                "--max-cycles", "2",
                "--interval-seconds", "1",
                "--min-cooldown-seconds", "0",
                "--state-file", str(sched_state),
                "--log-file", str(sched_log),
                "--test-cmd", f"{sys.executable} -c \"print('mock-no-publish-ok')\"",
            ],
            capture_output=True, text=True, timeout=20,
        )
        st = autonomous_ops.load_state(sched_state)
        ok1 = (
            proc.returncode == 0
            and st["totals"].get("published", 0) == 0
            and st["totals"].get("completed_no_publish", 0) == 2
        )
        results.append((
            "1. Daemon exit 0 without publish records completed_no_publish",
            ok1,
            f"rc={proc.returncode}, published={st['totals'].get('published')}, no_pub={st['totals'].get('completed_no_publish')}",
        ))

        # 2. Restart, stale-lock, anti-flood & skipped_cooldown preserves active lock
        rec_state = tmp_root / "recovery_state.json"
        ten_hours_ago = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=10)).isoformat()
        autonomous_ops.atomic_write_json(
            rec_state,
            {
                "schema_version": 2,
                "last_publish_at": ten_hours_ago,
                "in_progress": {"run_id": "crashed", "pid": 999999, "started_at": ten_hours_ago},
                "uncertain_delivery": None,
                "consecutive_failures": 0,
                "totals": {"runs": 1, "published": 1, "failed": 0, "skipped_cooldown": 0, "duplicates_blocked": 0, "quality_failures": 0, "completed_no_publish": 0},
                "recent_runs": [],
            },
        )
        due_after_outage, _, _ = autonomous_ops.check_due(state_file=rec_state)
        autonomous_ops.record_run_result("published", slug="post-after-outage", message_id=9000, state_file=rec_state)
        autonomous_ops.acquire_run_lock(state_file=rec_state, run_id="active-lock")
        autonomous_ops.record_run_result("skipped_cooldown", slug="x", state_file=rec_state, clear_lock=False)
        lock_preserved = autonomous_ops.load_state(rec_state).get("in_progress") is not None
        ok2 = due_after_outage is True and lock_preserved
        results.append(("2. Stale-lock recovery & skipped_cooldown preserves active lock", ok2, f"after_outage={due_after_outage}, lock_preserved={lock_preserved}"))

        # 3. Regression: norm_url() fixes .lstrip('www.') & preserves ?id=CVE-... while dropping utm_*
        u_w3 = codehub_schema.norm_url("https://www.w3.org/blog/2026/test/?utm_source=x#top")
        u_wired = codehub_schema.norm_url("https://www.wired.com/story/ai/")
        u_cve1 = codehub_schema.norm_url("https://www.cve.org/CVERecord?id=CVE-2026-145459")
        u_cve2 = codehub_schema.norm_url("https://www.cve.org/CVERecord?id=CVE-2026-138442")
        u_home = codehub_schema.norm_url("https://openai.com/")
        ok3 = (
            u_w3 == "w3.org/blog/2026/test"
            and u_wired == "wired.com/story/ai"
            and u_cve1 != u_cve2
            and "cve-2026-138442" in u_cve2.lower()
            and u_home == ""
        )
        results.append(("3. norm_url() preserves w3/wired & CVE query params, drops tracking/homepages", ok3, f"w3={u_w3}, wired={u_wired}, cve_distinct={u_cve1 != u_cve2}"))

        # 4. Safe mock Telegram sendPhoto multipart + archival + dedupe log guard
        pub_state = tmp_root / "pub_state.json"
        pub_hist = tmp_root / "pub_history.json"
        pub_dir = tmp_root / "published"
        pub_log = tmp_root / "pub_log.jsonl"
        drafts_dir = tmp_root / "drafts"
        MockTelegramHandler.mode = "ok"
        MockTelegramHandler.received.clear()

        d_photo = make_valid_draft(
            drafts_dir,
            "2026-12-27_mock-photo-post",
            "Mock CVE-2026-99999 Visual Security Patch",
            "https://www.cve.org/CVERecord?id=CVE-2026-99999",
        )
        rc_photo = pub.auto_publish(
            d_photo,
            chat_id="@test_mock_channel",
            token="MOCK_TOKEN",
            api_base=api_base,
            state_file=pub_state,
            history_file=pub_hist,
            published_dir=pub_dir,
            pub_log_file=pub_log,
        )
        # Ensure _append_publication_log_unique ignores duplicate slug
        pub._append_publication_log_unique(pub_log, {"slug": "2026-12-27_mock-photo-post", "message_id": 99999})
        log_count = sum(1 for l in pub_log.read_text(encoding="utf-8").splitlines() if l.strip())
        ok4 = (
            rc_photo == 0
            and log_count == 1
            and MockTelegramHandler.received[-1]["path"].endswith("/sendPhoto")
            and "multipart/form-data" in MockTelegramHandler.received[-1]["content_type"]
            and json.loads((pub_dir / "2026-12-27_mock-photo-post" / "approval.json").read_text())["mode"] == "autonomous"
        )
        results.append(("4. Mock sendPhoto + archival + dedupe log + approval mode", ok4, f"rc={rc_photo}, log_count={log_count}"))

        # 5. Duplicate prevention: distinct CVE allowed, same CVE blocked, follow-up CVE allowed
        dup_same_cve, _ = autonomous_ops.check_duplicate(
            "2026-12-27_other-slug",
            "Another Report on CVE-2026-99999",
            ["https://example.org/other-article"],
            history_file=pub_hist,
        )
        dup_diff_cve, _ = autonomous_ops.check_duplicate(
            "2026-12-27_different-cve",
            "Unrelated Flaw CVE-2026-88888 Discovered",
            ["https://www.cve.org/CVERecord?id=CVE-2026-88888"],
            history_file=pub_hist,
        )
        dup_followup, _ = autonomous_ops.check_duplicate(
            "2026-12-27_followup-cve",
            "Vendor Releases Patch Update for CVE-2026-99999",
            ["https://example.org/patch-notes"],
            history_file=pub_hist,
        )
        ok5 = dup_same_cve and (not dup_diff_cve) and (not dup_followup)
        results.append(("5. CVE-aware dedupe (blocks same CVE, allows distinct & follow-up)", ok5, f"same={dup_same_cve}, diff={dup_diff_cve}, followup={dup_followup}"))

        # 6. RTL, Telegram hashtag ZWNJ, Arabic chars, ASCII comma, punctuation & year-sentence checks
        bad_rtl_post = (
            "شرکت OpenAI در سال 2026. OpenAI نسخه جديد را معرفی کرد.\n"
            "قیمت ۱,۲۰۰ دلار است .\n"
            "این مدل می شود سریع‌تر اجرا شود.\n"
            "#برنامه‌نویسی #گیتهاب #هوش_مصنوعی"
        )
        rtl_errs = rtl.validate_rtl(bad_rtl_post)
        norm_out = rtl.normalize_rtl(bad_rtl_post)
        idempotent = rtl.normalize_rtl(norm_out) == norm_out
        ok6 = (
            any("ZWNJ" in e and "Hashtag" in e for e in rtl_errs)
            and any("Arabic keyboard" in e for e in rtl_errs)
            and any("ASCII ','" in e for e in rtl_errs)
            and any("Extra space before" in e for e in rtl_errs)
            and any("Missing ZWNJ" in e for e in rtl_errs)
            and any("English word 'OpenAI'" in e for e in rtl_errs)
            and "#برنامه_نویسی" in norm_out
            and "#گیت_هاب" in norm_out
            and "۱٬۲۰۰" in norm_out
            and idempotent
        )
        results.append(("6. RTL/hashtag ZWNJ/Arabic/punctuation/ZWNJ-mi checks & idempotent normalize", ok6, f"errs={len(rtl_errs)}, idempotent={idempotent}"))

        # 7. Human-writing lint catches ZWNJ-stripped clichés & placeholders
        hw_errs = hw.lint_text("در نهایت میتوان گفت که این پروژه [NEEDS VERIFICATION: stars] عالی است.")
        ok7 = len(hw_errs) >= 2
        results.append(("7. Human-writing lint catches normalized clichés & placeholders", ok7, f"errs={hw_errs}"))

        # 8. Preflight gate rejects ALL issues at once without mutating topic_history/state
        bad_draft = make_valid_draft(drafts_dir, "2026-12-27_bad-all", "Bad Story", "https://openai.com/", media_paths=[])
        (bad_draft / "post.html").write_text(
            "OpenAI قیمت ۱,۰۰۰ <bad> #برنامه‌نویسی\nمنابع: <a href=\"https://bit.ly/x\">x</a>",
            encoding="utf-8",
        )
        meta_b = json.loads((bad_draft / "meta.json").read_text(encoding="utf-8"))
        meta_b["credibility_status"] = "Rumored"
        meta_b["research_notes"] = "research/nonexistent.md"
        (bad_draft / "meta.json").write_text(json.dumps(meta_b), encoding="utf-8")
        pf_issues, _ = pub.run_quality_gate(
            bad_draft, meta_b, (bad_draft / "post.html").read_text(encoding="utf-8"), [], autonomous_ops.load_config(), require_review=False
        )
        ok8 = (
            any("Media required" in x for x in pf_issues)
            and any("Rumored" in x for x in pf_issues)
            and any("research_notes" in x for x in pf_issues)
            and any("shortener" in x for x in pf_issues)
            and any("Generic homepage" in x for x in pf_issues)
            and any("footer" in x.lower() for x in pf_issues)
            and any("ZWNJ" in x for x in pf_issues)
            and any("Hashtag count" in x for x in pf_issues)
        )
        results.append(("8. Full quality gate collects all failures in one pass", ok8, f"issues_caught={len(pf_issues)}"))

        # 9. Test-slug production safety guard (real API base blocked)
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
        results.append(("9. Production safety guard blocks _test_* slugs", prod_blocked, f"blocked={prod_blocked}"))

        # 10. HTTP 400 HTTPError fails cleanly (NO uncertain_timeout lock!), real timeout DOES lock!
        MockTelegramHandler.mode = "http_400"
        d_400 = make_valid_draft(drafts_dir, "2026-12-27_http-400-test", "HTTP 400 Rejection Test", "https://example.com/http-400")
        rc_400 = pub.auto_publish(
            d_400,
            chat_id="@test_mock_channel",
            token="MOCK_TOKEN",
            api_base=api_base,
            state_file=pub_state,
            history_file=pub_hist,
            published_dir=pub_dir,
            pub_log_file=pub_log,
            force_cooldown=True,
        )
        due_after_400, _, _ = autonomous_ops.check_due(state_file=pub_state, force=True)

        MockTelegramHandler.mode = "timeout"
        d_to = make_valid_draft(drafts_dir, "2026-12-27_timeout-test", "Timeout Recovery Test Story", "https://example.com/timeout-story")
        timeout_caught = False
        try:
            pub.auto_publish(
                d_to,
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
        due_after_to, to_msg, _ = autonomous_ops.check_due(state_file=pub_state, force=True)
        ok10 = (rc_400 == 1) and due_after_400 and timeout_caught and (not due_after_to) and ("uncertain timeout" in to_msg.lower())
        results.append(("10. HTTP 400 fails cleanly; real timeout locks uncertain_delivery", ok10, f"rc_400={rc_400}, due_400={due_after_400}, to_locked={not due_after_to}"))

        # 11. Isolated rank_topics.py test (writes to tmp_root, NEVER overwrites research/topic_queue.json!)
        rank_proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / ".agents" / "skills" / "topic-discovery" / "scripts" / "rank_topics.py"),
                "--input", str(ROOT / "research" / "topic_candidates.json"),
                "--queue-out", str(tmp_root / "queue.json"),
                "--radar-out", str(tmp_root / "radar.md"),
            ],
            capture_output=True, text=True,
        )
        ok11 = rank_proc.returncode == 0 and (tmp_root / "queue.json").exists() and (tmp_root / "radar.md").exists()
        results.append(("11. rank_topics.py isolated output & ranking", ok11, rank_proc.stdout.strip()))

        # 12. Workspace validator + HTML <tg-spoiler>/unescaped angle check + WEBP check + daily summary
        val_proc = subprocess.run([sys.executable, str(ROOT / "scripts" / "validate_workspace.py")], capture_output=True, text=True)
        spoiler_ok = pub.validate_html_tags("<b>تست</b> <tg-spoiler>راز</tg-spoiler>") == []
        unesc_bad = len(pub.validate_html_tags("مقایسه x < y")) > 0
        summary_path = autonomous_ops.generate_daily_summary(
            history_file=pub_hist,
            state_file=pub_state,
            out_dir=tmp_root / "summaries",
            radar_file=tmp_root / "radar.md",
        )
        ok12 = val_proc.returncode == 0 and spoiler_ok and unesc_bad and summary_path.exists()
        results.append(("12. Workspace validator, HTML checks & isolated daily summary", ok12, f"{val_proc.stdout.strip()} | spoiler={spoiler_ok}, unesc_caught={unesc_bad}"))

        # 13. Optional live read-only Telegram Bot API health check
        if live:
            hc_ok, hc_info = autonomous_ops.telegram_health_check()
            results.append(("13. Live read-only Telegram Bot API health check", hc_ok, json.dumps(hc_info, ensure_ascii=False)))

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
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true", help="Include read-only live Telegram API check")
    args = parser.parse_args()
    raise SystemExit(run_tests(live=args.live))
