---
name: autonomous-pipeline
description: >-
  End-to-end 24/7 autonomous 1-hour CodeHub publishing runbook. Orchestrates
  5 specialized subagents (.agents/subagents/) across DISCOVER -> RESEARCH ->
  SELECT -> WRITE -> HUMANIZE -> FORMAT RTL -> CREATE MEDIA -> QUALITY CHECK ->
  PUBLISH -> RECORD -> MONITOR without manual approval.
---

# CodeHub Autonomous 1-Hour Pipeline (`autonomous-pipeline`)

This skill governs every scheduled 1-hour autonomous run of **CodeHub** (`@codeeehub`). Manual approval is **not** required for scheduled runs; instead, every automated editorial, factual, style, RTL, media, length, duplicate, and safety gate MUST pass before publishing.

## Specialist Subagents (`.agents/subagents/`)

Because `define_subagent` registrations only live for one conversation, each fresh run MUST load `.agents/subagents/<name>.md` and register these 5 specialists via `define_subagent` (skip any already defined in the current session):

1. `codehub-researcher` — `topic-discovery`, `content-planning`, `content-research` -> `research/<slug>.md`
2. `codehub-writer` — `post-writing` -> `drafts/<slug>/post.html` + `meta.json`
3. `codehub-editor-rtl` — `human-writing` + `persian-rtl-formatting` -> lint/RTL clean `post.html`
4. `codehub-visuals` — `visual-production` (`image-generator` or verified official media) -> `media/...` + `meta.json`
5. `codehub-qa-publisher` — `quality-review` + `telegram-approval-publishing` -> `review.md` + `--auto-publish`

See [`.agents/subagents/README.md`](../../subagents/README.md) for the exact orchestration handoffs.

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

## Step 1–3: DISCOVER, SELECT & RESEARCH (`codehub-researcher`)
- Run focused `search_web` sweeps across the 7 CodeHub intelligence domains (AI, Tech Companies, Software Development, Hardware & Computing, Cybersecurity & Privacy, Science & Emerging Tech, Internet & Digital Industry), developer/indie-creator AI culture, AND trending/most-starred GitHub repositories.
- Check `state/topic_history.json` and `logs/publication_history.jsonl` to see recent domains and already-covered stories.
- Save candidates to `research/topic_candidates.json` and rank with:
  ```bash
  python3 .agents/skills/topic-discovery/scripts/rank_topics.py --input research/topic_candidates.json
  ```
- **Fallback when there is no fresh breaking news:** Do NOT invent news or publish low-value tool/repo filler. Pick a high-value recent uncovered story, a deeper technical explainer/comparison, or a meaningful engineering insight aligned with `EDITORIAL_MIX.md`.
- Pick the single strongest, non-duplicate candidate with **one explicit primary audience** (`Beginner`, `Intermediate`, `Advanced`, or `General technology audience`). Verify uniqueness:
  ```bash
  python3 scripts/autonomous_ops.py --check-duplicate "<slug>" "<title>" --sources <url1> <url2>
  ```
  If duplicate (exit code 1), pick the next ranked candidate.
- Verify from primary announcements, release notes, papers, or official blogs. Resolve any redirect URLs to direct canonical URLs. Verify original publication date vs event date and confirm credibility (`Confirmed` or verified `Reported` — NEVER publish `Rumored` or `Speculative` as confirmed facts).
- Save structured notes to `research/<slug>.md` separating Facts from Analysis.

## Step 4: WRITE (`codehub-writer`)
- Select the matching template in `templates/` (`06-technology-news.md`, `07-security-alert.md`, `14-industry-analysis.md`, `01-educational-tutorial.md`, `08-technical-comparison.md`, etc.).
- Draft `drafts/<slug>/post.html` and `drafts/<slug>/meta.json` in natural CodeHub Persian (`محاوره‌ایِ فنی و طبیعی`), explaining *why it matters*, target **350–650 rendered chars** (hard cap `<= 750` chars, `<= 900` only with code), 2–3 crisp paragraphs, direct canonical source links, 3–5 Persian-first canonical hashtags, and footer `🔴 <a href="https://t.me/codeeehub">&lt;CodeHub/&gt;</a>`.

## Step 5: HUMANIZE & FORMAT RTL (`codehub-editor-rtl`)
- Rewrite for human rhythm and zero AI clichés (at most 2 passes), then run:
  ```bash
  python3 .agents/skills/persian-rtl-formatting/scripts/rtl_format_check.py --normalize drafts/<slug>/post.html
  python3 .agents/skills/human-writing/scripts/lint_human_writing.py drafts/<slug>/post.html
  python3 .agents/skills/persian-rtl-formatting/scripts/rtl_format_check.py drafts/<slug>/post.html
  ```
- Fix every reported issue until both scripts exit `0`.

## Step 6: CREATE MEDIA (`codehub-visuals` — Mandatory per `config/autonomous_config.json`)
- `require_media` is `true`: every autonomous post MUST attach a strong visual asset (`media_paths` non-empty, `intended_action: "sendPhoto"` or `"sendVideo"`).
- Prefer verified real screenshots/official assets for tools, websites, and GitHub repos (never fabricate real product UIs). For news/concepts/security/hardware/science, generate a high-contrast 16:9 dark-mode editorial illustration via `image-generator` (text-free or short exact English labels only; never garbled Persian).
- Always inspect the final image via `read_file` and enforce `<= 750` rendered caption chars (`<= 900` with code).

## Step 7–8: QUALITY GATE & PUBLISH (`codehub-qa-publisher`)
- Audit facts, dates, credibility, audience calibration, Persian fluency, RTL rendering, links, HTML balance, attached image via `read_file`, and Telegram character limits.
- Re-run `lint_human_writing.py` and `rtl_format_check.py`.
- Write `drafts/<slug>/review.md` with explicit `**Status:** \`PASS\`` (or `FAIL`).
- If `FAIL`, stop and route the exact fixes back to the owning subagent; never publish a failed draft.
- If `PASS`, run:
  ```bash
  python3 .agents/skills/telegram-approval-publishing/scripts/publish_telegram.py --auto-publish drafts/<slug>
  ```
- This script enforces all automated gates (review `PASS`, RTL, human-writing, HTML balance, length limit, mandatory media, duplicate check, cooldown guard, non-test guard), publishes via Bot API, records `message_id` in `logs/publication_history.jsonl`, archives to `published/<slug>/`, updates `state/topic_history.json` & `state/scheduler_state.json`, and refreshes `logs/daily_summaries/YYYY-MM-DD.md`.
- **Timeout Safety:** If a network timeout occurs, `publish_telegram.py` records `uncertain_timeout` and exits non-zero. **Never blindly retry** without checking Telegram channel state first.
