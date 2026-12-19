# CodeHub Content OS — Quality Control & Test Report (`logs/TEST_REPORT.md`)

**Test Date:** 2026-12-19  
**Live Telegram Sends:** `0` (all publishing checks ran in `--dry-run` or blocked-publish mode)

## Workspace & Antigravity Compatibility Check
- `python3 scripts/validate_workspace.py`: **PASS** (`AGENTS.md=3450B` < 24,000B limit, 7 skills with valid YAML `name`/`description`, 13 numbered templates, `.git` initialized).

## 9-Scenario Test Matrix

| Test # | Scenario | Result | Evidence / Verification |
| :---: | :--- | :---: | :--- |
| **1** | Tool Introduction (`Biome`) | **PASS** | Researched via `search_web` (`biomejs.dev`, `MIT OR Apache-2.0`); drafted in `drafts/_test_1_tool/post.html`; locked & verified in `approved/_test_1_tool` (`sendMessage`, 597 rendered chars). |
| **2** | Beginner JS Tutorial (`==` vs `===`) | **PASS** | Calibrated for `Beginner`; drafted in `drafts/_test_2_js_tutorial/post.html`; locked & verified (`sha256=f71c62...`). |
| **3** | Advanced Software Engineering (`Outbox Pattern`) | **PASS** | Calibrated for `Professional` (atomicity, CDC/Debezium, idempotency); drafted in `drafts/_test_3_advanced_eng/post.html`; locked & verified (`sha256=090af9...`). |
| **4** | Open-Source GitHub Repo (`astral-sh/uv`) | **PASS** | Verified repo URL & dual `MIT`/`Apache-2.0` license via `search_web`; drafted in `drafts/_test_4_github/post.html`; locked & verified (`sha256=c5dafe...`). |
| **5** | Visual Educational Content (`Cache-Aside` diagram) | **PASS** | Generated 1:1 dark-tech diagram (`media/generated/test-cache-flow.jpg`) via `image-generator`, visually inspected via `read_file` (crisp labels, zero garbled text), caption <=1024 chars, `--dry-run` verified `method=sendPhoto`. |
| **6** | Current Technology News (`Python 3.14`) | **PASS** | Verified PEP 649/750/779/784 against official `docs.python.org/3.14` via `search_web`; drafted in `drafts/_test_6_news/post.html`; locked & verified (`sha256=0d330f...`). |
| **7** | Approval Protection (`approved=false` & `"Looks good"`) | **PASS** | Both `approved=false` and `approval_statement="Looks good"` were rejected by `publish_telegram.py` with exit code `1` (`ERROR: Publication blocked`). |
| **8** | Approval Version Integrity (post-approval edit) | **PASS** | Initial explicit approval passed `--dry-run`; appending 1 space to `approved/_test_1_tool/post.html` triggered `ERROR: Publication blocked: content or media changed after approval (SHA-256 mismatch)` (exit code `1`). |
| **9** | Missing Integration (unset env vars) | **PASS** | Running `publish_telegram.py --publish approved/_test_1_tool` without `TELEGRAM_BOT_TOKEN` / `TELEGRAM_CHAT_ID` exited with code `2`: `ERROR: Missing Telegram configuration. Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID.` |

## Issue Found & Fixed During Testing
- During Test 8, `publish_telegram.py` originally called `.strip()` on `post.html` before computing the SHA-256 hash, which allowed trailing whitespace edits to pass. Fixed by hashing the exact raw `post.html` text; re-verified Test 8 passes cleanly.
