---
name: autonomous-pipeline
description: >-
  End-to-end 24/7 autonomous 2-hour CodeHub publishing runbook. Executes
  DISCOVER -> RESEARCH -> SELECT -> WRITE -> HUMANIZE -> FORMAT RTL -> CREATE
  MEDIA -> QUALITY CHECK -> PUBLISH -> RECORD -> MONITOR without manual approval.
---

# CodeHub Autonomous 2-Hour Pipeline (`autonomous-pipeline`)

This skill governs every scheduled 2-hour autonomous run of **CodeHub** (`@codeeehub`). Manual approval is **not** required for scheduled runs; instead, every automated editorial, factual, style, RTL, duplicate, and safety gate MUST pass before publishing.

---

## Step 0: Guard Check & Lock (Prevent Flooding / Overlap)
1. Run:
   ```bash
   python3 scripts/autonomous_ops.py --seed-history
   python3 scripts/autonomous_ops.py --check-due
   ```
   - If exit code is `10` (`SKIPPED_COOLDOWN`, `SKIPPED` in-progress lock, or `BLOCKED` uncertain timeout), **stop immediately** and do not publish. Never flood the channel after a restart or outage.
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
- Draft `drafts/<slug>/post.html` and `drafts/<slug>/meta.json` in natural CodeHub Persian (`محاوره‌ایِ فنی و طبیعی`), explaining *why it matters*, with direct canonical source links, 3–5 Persian-first canonical hashtags, and footer `🔴 <a href="https://t.me/codeeehub">&lt;CodeHub/&gt;</a>`.

## Step 5: HUMANIZE & FORMAT RTL (`human-writing` + `persian-rtl-formatting`)
- Rewrite for human rhythm and zero AI clichés, then run:
  ```bash
  python3 .agents/skills/persian-rtl-formatting/scripts/rtl_format_check.py --normalize drafts/<slug>/post.html
  python3 .agents/skills/human-writing/scripts/lint_human_writing.py drafts/<slug>/post.html
  python3 .agents/skills/persian-rtl-formatting/scripts/rtl_format_check.py drafts/<slug>/post.html
  ```
- Fix every reported issue until both scripts exit `0`.

## Step 6: CREATE MEDIA (`visual-production`, Only When Useful)
- Attach media ONLY if it materially improves the post (never fabricate UI screenshots; keep generated graphics text-free or short English labels; verify via `read_file`; enforce `<= 1,024` rendered caption chars for photo/video posts).
- For fast-moving news, security alerts, and concise industry analysis, text-only (`media_paths: []`) is preferred.

## Step 7: QUALITY GATE (`quality-review`)
- Audit facts, dates, credibility, audience calibration, Persian fluency, RTL rendering, links, HTML balance, and Telegram character limits.
- Write `drafts/<slug>/review.md` with explicit `**Status:** \`PASS\`` (or `FAIL`).
- If `FAIL`, fix the draft or select the next candidate; never publish a failed draft.

## Step 8: PUBLISH & RECORD (`publish_telegram.py --auto-publish`)
- Run:
  ```bash
  python3 .agents/skills/telegram-approval-publishing/scripts/publish_telegram.py --auto-publish drafts/<slug>
  ```
- This script enforces all automated gates (review `PASS`, RTL, human-writing, HTML balance, length limit, duplicate check, cooldown guard, non-test guard), publishes via Bot API, records `message_id` in `logs/publication_history.jsonl`, archives to `published/<slug>/`, updates `state/topic_history.json` & `state/scheduler_state.json`, and refreshes `logs/daily_summaries/YYYY-MM-DD.md`.
- **Timeout Safety:** If a network timeout occurs, `publish_telegram.py` records `uncertain_timeout` and exits non-zero. **Never blindly retry** without checking Telegram channel state first.
