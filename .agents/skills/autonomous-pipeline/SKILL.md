---
name: autonomous-pipeline
description: >-
  End-to-end 24/7 autonomous 4-hour CodeHub publishing runbook. Executes
  DISCOVER -> RESEARCH -> SELECT -> WRITE -> HUMANIZE -> FORMAT RTL -> CREATE
  MEDIA -> PREFLIGHT & QUALITY CHECK -> PUBLISH -> RECORD -> MONITOR without manual approval.
---

# CodeHub Autonomous 4-Hour Pipeline (`autonomous-pipeline`)

This skill governs every scheduled 4-hour autonomous run of **CodeHub** (`@codeeehub`). Manual approval is **not** required for scheduled runs; instead, every automated editorial, factual, style, RTL, hashtag, schema, media, duplicate, and safety gate MUST pass before publishing.

> **Mandatory Subagent Model:** Pass `Model: "Gemini Hydrogen (Medium)"` on every `invoke_subagent` call (all 5 specialists and any nested subagent) under all conditions — **never** `"inherit"`.

---

## Step 0: Guard Check, Balance & Lock (Prevent Flooding / Overlap)
1. Run:
   ```bash
   python3 scripts/autonomous_ops.py --seed-history --refresh-existing
   python3 scripts/autonomous_ops.py --check-due
   python3 scripts/autonomous_ops.py --balance
   ```
   - If `--check-due` exits `10` (`SKIPPED_COOLDOWN`, `SKIPPED` in-progress lock, or `BLOCKED` uncertain timeout), **stop immediately** and do not publish. Never flood the channel after a restart or outage.
   - Use `--balance` to prioritize under-represented domains (AI, Tech Companies) and audiences (`Beginner`, `Advanced`).
2. Acquire the run lock:
   ```bash
   python3 scripts/autonomous_ops.py --acquire-lock
   ```

## Step 1: DISCOVER (`topic-discovery`)
- Run focused `search_web` sweeps across the 7 CodeHub intelligence domains (AI, Tech Companies, Software Development, Hardware & Computing, Cybersecurity & Privacy, Science & Emerging Tech, Internet & Digital Industry).
- Check `state/topic_history.json` and `logs/publication_history.jsonl` to see recent domains and already-covered stories.
- Save candidates to `research/topic_candidates.json` and rank with:
  ```bash
  python3 .agents/skills/topic-discovery/scripts/rank_topics.py --input research/topic_candidates.json
  ```
- **Fallback when there is no fresh breaking news:** Do NOT invent news or publish low-value tool/repo filler. Pick a high-value recent uncovered story, a deeper technical explainer/comparison, or a meaningful engineering insight aligned with `EDITORIAL_MIX.md`.

## Step 2: SELECT (`content-planning`)
- Pick the single strongest, non-duplicate candidate that balances recent domain coverage and has **one explicit primary audience** (`Beginner`, `Intermediate`, `Advanced`, or `General technology audience`).
- Verify uniqueness before researching:
  ```bash
  python3 scripts/autonomous_ops.py --check-duplicate "<slug>" "<title>" --sources <url1> <url2>
  ```
  If duplicate (exit code 1), pick the next ranked candidate.

## Step 3: RESEARCH (`content-research`)
- Verify from primary announcements, release notes, papers, or official blogs.
- Resolve any redirect URLs to direct canonical URLs.
- Verify original publication date vs event date and confirm credibility (`Confirmed` or verified `Reported` — NEVER publish `Rumored` or `Speculative` as confirmed facts).
- Save structured notes to `research/<slug>.md` separating Facts from Analysis.

## Step 4: WRITE (`post-writing`)
- Select the matching template in `templates/` (`06-technology-news.md`, `07-security-alert.md`, `14-industry-analysis.md`, `01-educational-tutorial.md`, `08-technical-comparison.md`, etc.).
- Draft `drafts/<slug>/post.html` (target **350–650 rendered chars**, hard cap **`<= 750`** or **`<= 900`** with `<pre>`) and canonical `drafts/<slug>/meta.json` (`slug`, `title`, `category`, `audience`, `credibility_status`, `template`, `event_date`, `publication_date`, `research_notes`, `sources`, `parse_mode: "HTML"`, `intended_action: "sendPhoto"`, `media_paths`, `created_at`).
- Use direct canonical article/advisory/repo links (never shorteners or generic news homepages), 3–5 Persian-first **underscore** hashtags (NO ZWNJ inside hashtags!), and footer `🔴 <a href="https://t.me/codeeehub">&lt;CodeHub/&gt;</a>`.

## Step 5: HUMANIZE & FORMAT RTL (`human-writing` + `persian-rtl-formatting`)
- Rewrite for human rhythm and zero AI clichés, then run:
  ```bash
  python3 .agents/skills/persian-rtl-formatting/scripts/rtl_format_check.py --normalize drafts/<slug>/post.html
  python3 .agents/skills/human-writing/scripts/lint_human_writing.py drafts/<slug>/post.html
  python3 .agents/skills/persian-rtl-formatting/scripts/rtl_format_check.py drafts/<slug>/post.html
  ```
- Fix every reported issue until both scripts exit `0`.

## Step 6: CREATE MEDIA (`visual-production`, MANDATORY per `config/autonomous_config.json`)
- `require_media` is `true`: every autonomous post MUST attach a verified **16:9 dark-mode PNG/JPG** asset saved under `media/generated/<slug>.jpg` (or `.png`) or a real official screenshot under `media/source/` (never inside `drafts/.../media/`, never `.webp` for `sendPhoto`).
- Never fabricate real UI screenshots; keep generated art text-free or short exact English labels; inspect every final asset via `read_file`; update `media_paths` and `intended_action: "sendPhoto"` in `drafts/<slug>/meta.json`.

## Step 7: PREFLIGHT & QUALITY GATE (`quality-review`)
- Run the non-mutating full preflight check first (does NOT pollute `quality_failures` or `topic_history.errors`):
  ```bash
  python3 .agents/skills/telegram-approval-publishing/scripts/publish_telegram.py --preflight drafts/<slug>
  ```
- Audit facts, dates, credibility, audience calibration, Persian fluency, RTL & hashtag safety, links, media via `read_file`, and UTF-16 + editorial caps.
- Write `drafts/<slug>/review.md` with explicit `**Status:** \`PASS\`` (or `FAIL`). Never invoke `--auto-publish` before `review.md` exists and records `PASS`.

## Step 8: PUBLISH & RECORD (`publish_telegram.py --auto-publish`)
- Run:
  ```bash
  python3 .agents/skills/telegram-approval-publishing/scripts/publish_telegram.py --auto-publish drafts/<slug>
  ```
- This script enforces all automated gates (review `PASS`, RTL, human-writing, HTML balance, length limit, duplicate check, cooldown guard, non-test guard), publishes via Bot API, records `message_id` in `logs/publication_history.jsonl`, archives to `published/<slug>/`, updates `state/topic_history.json` & `state/scheduler_state.json`, and refreshes `logs/daily_summaries/YYYY-MM-DD.md`.
- **Timeout Safety:** If a network timeout occurs, `publish_telegram.py` records `uncertain_timeout` and exits non-zero. **Never blindly retry** without checking Telegram channel state first.

## Step 9: COMMIT & PUSH (After Each Publish)
- After a verified `message_id` and archival in `published/<slug>/`, commit the post's `drafts/<slug>/`, `published/<slug>/`, `research/<slug>.md`, `media/`, `logs/`, and `state/` changes, fast-forward/merge to `master` if running in a worktree, and push to `origin/master` (using `GITHUB_TOKEN` from `.env` in-memory via `http.extraheader` or `GIT_ASKPASS`; never write tokens to remote URLs or logs).
