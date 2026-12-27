# CodeHub Published Posts Audit & Systemic Fix Report (2026-12-27)

Full audit of all **93 archived published posts** (`published/`, `94` JSONL entries in `logs/publication_history.jsonl`, message IDs `329`–`462`), pipeline scripts, config, guidelines, skills, subagents, media assets, and persistent state.

> **Archival Integrity Policy:** Historical `published/*/post.html`, `published/*/manifest.json`, and `published/*/approval.json` files were **not** mutated so the forensic record of what was actually sent to `@codeeehub` remains intact. All fixes target the root causes in code, validators, schemas, guidelines, skills, subagents, and re-indexed `state/topic_history.json`.

---

## 1. Root-Cause Summary (Bugs Found & Fixed)

| # | Severity | Issue Found Across 93 Posts | Root Cause | Fix Implemented |
| :---: | :---: | :--- | :--- | :--- |
| 1 | **Critical** | `cve.org/CVERecord?id=CVE-2026-138442` (ServiceNow) & `CVE-2026-13403` (Trellix HX) falsely blocked as duplicates of Apple `CVE-2026-145459`; `www.w3.org` corrupted to `3.org` and `www.wired.com` to `ired.com`. | `norm_url()` in both `autonomous_ops.py` and `rank_topics.py` used `.lstrip("www.")` instead of `.removeprefix("www.")` and stripped all query strings. | Centralized `codehub_schema.norm_url()` (`.removeprefix("www.")`, strips tracking params, preserves identity query params) + added CVE-ID aware deduplication (allows distinct CVEs & material patch/follow-up updates). |
| 2 | **Critical** | **45 of 93 posts (`48.4%`)** had **broken clickable hashtags on Telegram** (58 hashtag occurrences with `U+200C` ZWNJ such as `#برنامه‌نویسی`, `#سخت‌افزار`, `#آسیب‌پذیری`, `#متن‌باز`, `#گیت‌هاب`). | Telegram splits hashtag entities on `U+200C`. `CHANNEL_GUIDELINES.md` itself mistakenly listed `#برنامه‌نویسی`, and `rtl_format_check.py` never checked ZWNJ inside hashtags. | Added Telegram-safe hashtag validator & auto-normalizer (converts ZWNJ → `_` and canonicalizes 11 split variants like `#گیتهاب` → `#گیت_هاب`, `#روزصفر` → `#روز_صفر`, `#شرکتهای_فناوری` → `#شرکت_های_فناوری`); updated `CHANNEL_GUIDELINES.md` & all skills/subagents. |
| 3 | **Critical** | `urllib.error.HTTPError` (subclass of `URLError`) could misclassify deterministic Telegram HTTP 400/403/429 rejections as `uncertain_timeout`, freezing the scheduler. | `post_telegram()` caught `(TimeoutError, urllib.error.URLError)` without catching `HTTPError` first. | Handled `urllib.error.HTTPError` first: parses Telegram JSON error body cleanly (`ok: False`), locking `uncertain_delivery` only on real timeouts, connection failures, or unconfirmed 5xx errors. |
| 4 | **Critical** | Fragmented `meta.json` schema (`48` distinct keys across 92 posts; 22 category aliases; `sources`/`source_links`/`source_urls`/`primary_sources`; `audience`/`target_audience`/`primary_audience`). Left `topic_history.json` with **22 empty `sources`**, **63 empty `pillar`**, **36 empty `audience`**. | No shared schema validator; `autonomous_ops.py` & `publish_telegram.py` read only `sources` / `pillar`, ignoring `source_links`, `source_urls`, `category`, `domain`, and HTML links. | Created `scripts/codehub_schema.py` as single source of truth; added `canonicalize_meta()` & `validate_meta()`; upgraded `--seed-history --refresh-existing` and backfilled all **93** entries in `state/topic_history.json` (`0` empty sources, `0` empty category, `0` empty audience). |
| 5 | **High** | **19 of 21 `quality_gate` errors** were premature `missing review.md` invocations polluting `quality_failures` & `topic_history.errors`. | No non-mutating preflight CLI; `publish_telegram.py` failed fast on the first issue and mutated failure counters on preflight checks. | Added `publish_telegram.py --preflight drafts/<slug>` and unified `run_quality_gate()` returning **all** issues in one pass without mutating `state/` or `topic_history.json`. Updated `quality-review` and `codehub-qa-publisher` to run `--preflight` before `review.md` / `--auto-publish`. |
| 6 | **High** | `2026-12-19_openai-gpt-live-1-2` was **published twice** (`msg 330` & `msg 331`, 30 min apart), and `logs/publication_history.jsonl` has **94 entries for 93 slugs**. | Manual `--publish` lacked duplicate checks, archival, `topic_history` updates, and JSONL deduplication. | Hardened manual `--publish` with `_test_` guard, HTML check, duplicate check, archival, `topic_history` update, and `_append_publication_log_unique()`. |
| 7 | **High** | `codehub_daemon.py` falsely recorded `"published"` (`slug="daemon-cycle"`) whenever a child process exited `0` without recording a publish; prompt still said `2-hour` and optional media; hardcoded `agy` path. | Missing distinct non-publish exit status in `codehub_daemon.py`. | Added `completed_no_publish` status, updated prompt to `1-hour` + mandatory media + `--preflight`, and added `shutil.which("agy")` fallback. |
| 8 | **High** | `record_run_result()` unconditionally cleared `in_progress = None`, allowing `skipped_cooldown` calls to clobber another running process's lock. | Missing `clear_lock` flag. | Added `clear_lock=False` for `skipped_cooldown` in `publish_telegram.py` and `autonomous_ops.py`. |
| 9 | **High** | **5 cooldown violations (`< 3000s`)**: `msg 331` (1814s), `msg 332` (53s), `msg 384` (575s), `msg 419` `rattlecraft` (2021s), `msg 420` (1621s). | Early manual tests + **split-brain `state/scheduler_state.json`** between `master` and separate `j3` git worktree. | Added `CODEHUB_STATE_DIR` env var support + single-writer checkout policy in `APPROVAL_POLICY.md`. |
| 10 | **Medium** | `publish_telegram.py` lacked URL quality checks (5 generic homepage URLs in Dec 19 posts: `openai.com/`, `macrumors.com/`, `decrypt.co/`), UTF-16 length check, unescaped `<`/`>`/`&` checks, `<tg-spoiler>` support, `<pre\b` regex, footer check, hashtag checks, and magic-byte media validation (caught `.webp` in `2026-12-26_azakhary-humanoit-3d-editor`). | Minimal initial validator checks. | Added all checks in `codehub_schema.py` & `publish_telegram.py`'s `run_quality_gate()`. |
| 11 | **Medium** | `rtl_format_check.py` missed Arabic `ي`/`ك`/`ة`, ASCII comma inside Persian numbers (`۱,۰` in `rattlecraft`), extra spaces before punctuation (`ض .`), missing ZWNJ (`می شود`), year-ending English-first sentences (`2026. OpenAI`), and skipped normalizing segments containing `#` or URLs. `lint_human_writing.py` missed ZWNJ-stripped clichés (`میتوان گفت`) and leftover placeholders (`[NEEDS VERIFICATION: ...]`). | Incomplete regexes & unnormalized matching. | Upgraded both linters + fixed `normalize_rtl()` to be safe, targeted, and idempotent. Fixed `_mask_protected_inline()` false positive around `<code>...</code>،`. |
| 12 | **Medium** | `.agents/subagents/` was missing from the branch checkout (only in checkpoint `401b5239`), and docs contradicted `config/autonomous_config.json` (`2-hour` & `"text-only preferred"` vs `3600s` & `require_media: true`). | Branch divergence & outdated skill docs. | Restored `.agents/subagents/*.md`, updated all docs/skills/subagents, and added `.agents/subagents/` + config checks to `scripts/validate_workspace.py`. |
| 13 | **Medium** | `test_autonomous_system.py` overwrote live `research/topic_queue.json` & `research/topic_radar.md`, lacked media fixture for `require_media: true`, and had no regression tests for real bugs. | Hardcoded output paths & stale test fixtures. | Added `--queue-out`/`--radar-out` to `rank_topics.py`, made live API check opt-in (`--live`), and expanded suite to **12 isolated regression & E2E tests (12/12 PASS)**. |

---

## 2. Historical Post Findings (Preserved As-Is, Flagged for Owner Decision)

These items live in already-published archives or live Telegram history — left untouched pending owner direction:

- **Duplicate live Telegram post:** `2026-12-19_openai-gpt-live-1-2` sent twice (`msg 330` & `msg 331`, 30 min apart) — delete one manually in Telegram if still visible.
- **Manifest SHA-256 mismatch (1 of 92):** `2026-12-19_openai-gpt-live-1-2` (`live=371890be93 != manifest=13298c205d`) — edited pre-git after publishing.
- **Legacy pre-pipeline archive (1):** `2026-12-17_ipok-vpn-check` stores `ipok-post.md` + `ipok-post.jpg` instead of `post.html`/`meta.json`/`manifest.json`.
- **Media path stored inside `drafts/` only (1):** `2026-12-26_nvidia-nano-code2video` references `media/nano-code2video-hero.jpg` in `meta.json`, while the actual file (matching `manifest.json` SHA-256) lives at `drafts/2026-12-26_nvidia-nano-code2video/media/nano-code2video-hero.jpg`.
- **`.webp` image sent via `sendPhoto` (1):** `2026-12-26_azakhary-humanoit-3d-editor` (`humanoit-banner.webp`). New gate enforces PNG/JPG.
- **Missing `research/<slug>.md` notes (3):** `2026-12-26_nvidia-nano-code2video`, `2026-12-26_us-export-controls-cloud-ai-chips`, `2026-12-26_yougov-transatlantic-ai-distrust-poll` (plus legacy `ipok-vpn-check`).
- **Pre-policy / merged-branch length & slug anomalies (6):** 4 early `sendMessage` posts (`1200`–`2532` chars), `2026-12-19_openai-skydive` (`973`), and `rattlecraft-photoshop-rattle` (`909` chars on `sendPhoto`, missing `YYYY-MM-DD_` slug prefix, `intended_action: "publish_photo"`, `۱,۰` ASCII comma, missing `credibility_status`).
- **Broken ZWNJ hashtags (58 occurrences across 45 posts)** & **4 non-canonical hashtags** (`#گیتهاب`, `#روزصفر`, `#شرکتهای_فناوری`) on previously sent Telegram messages — edit only if you want historical channel cleanup; all **future** posts are blocked automatically if they contain ZWNJ hashtags.
- **Generic homepage source URLs (5 occurrences on Dec 19 posts):** `openai.com/`, `macrumors.com/`, `decrypt.co/` on `2026-12-19_openai-gpt-live-1-2` and `2026-12-19_openai-skydive`.
- **Unpublished/stale drafts (`3`):** `2026-12-23_anthropic-claude-5-6-short` (superseded), `apple-ios-27-3-1-zero-day-cve-2026-145459` (duplicate of published post + missing PNG), `nodejs-27-alpha-v8-15-6` (missing PNG).
- **Orphan media files (`7`):** `media/generated/humanoit-editor.webp`, `test-cache-flow.jpg`, `2026-12-23_claude-5-6.jpg`, plus 4 intermediate `.html` card files.
- **Missing Telegram `message_id` gap `334`–`373` (40 IDs):** Pre-autonomous manual/deleted channel posts between Dec 19 and Dec 23.
- **Scheduler counter note:** `totals.published` (`88`) exceeds `totals.runs` (`87`) because earlier runs published without calling `--acquire-lock`.

---

## 3. Editorial & Audience Balance (All 92 Standard Posts & Last-30 Rolling Window)

- **All 92 Posts (normalized across 7 canonical domains):**
  - `Software Development & Programming`: `23` (`25.0%` vs `15–20%` — **over**)
  - `Artificial Intelligence`: `17` (`18.5%` vs `25–30%` — **under**)
  - `Cybersecurity & Privacy`: `17` (`18.5%` vs `10–15%` — **over**)
  - `Technology Companies & Industry`: `12` (`13.0%` vs `15–20%` — **under**)
  - `Hardware & Computing`: `9` (`9.8%` vs `10–15%` — borderline)
  - `Internet & Digital Industry`: `7` (`7.6%` vs `5–10%` — ok)
  - `Science & Emerging Technologies`: `7` (`7.6%` vs `5–10%` — ok)
- **Last-30 Rolling Window (`autonomous_ops.py --balance --window 30`):**
  - Recommended next categories: **`Technology Companies & Industry`**, **`Artificial Intelligence`**, **`Science & Emerging Technologies`**.
  - Recommended next audiences: **`Advanced`** (only `2/92` = `2.2%` overall!), **`Beginner`** (only `1/92` = `1.1%` overall!) — `Intermediate` is `55.4%` (`51/92`) and `General technology audience` is `41.3%` (`38/92`).
  - `github.com`-only repo posts: `14/92` (`15.2%` overall; `4/30` = `13.3%` in last 30).

---

## 4. Verification & New Permanent Tooling

- **`scripts/codehub_schema.py`** — Canonical schema, URL/CVE normalizer, Telegram-safe hashtag normalizer, HTML/UTF-16 helpers, magic-byte media validator.
- **`scripts/audit_published.py`** — One-command read-only health audit (`python3 scripts/audit_published.py [--json]`).
- **`autonomous_ops.py --balance`** — Live rolling-window category/audience balance recommender.
- **`autonomous_ops.py --seed-history --refresh-existing`** — Idempotent backfill & canonicalization of `state/topic_history.json`.
- **`publish_telegram.py --preflight drafts/<slug>`** — Non-mutating full gate check (all failures reported together before `review.md` / `--auto-publish`).
- **`scripts/test_autonomous_system.py`** — **12/12 PASS** (zero live Telegram calls, zero workspace side effects).
- **`scripts/validate_workspace.py`** — **PASS** (`11` skills, `5` subagents, `14` templates, config sanity).
