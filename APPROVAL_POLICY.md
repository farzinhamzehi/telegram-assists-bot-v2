# CodeHub Publishing & Safety Policy (`APPROVAL_POLICY.md`)

> **Active Production Mode:** **Autonomous 24/7 Publishing (Every 2 Hours)** — explicitly authorized by the channel owner on `2026-12-19` (`config/autonomous_config.json`).

---

## 1. Mode A: Autonomous 24/7 Publishing (Active Default)

Scheduled runs executed under `.agents/skills/autonomous-pipeline/SKILL.md` publish automatically to `@codeeehub` via `publish_telegram.py --auto-publish drafts/<slug>` **without waiting for manual approval**, provided **every** automated gate passes:

1. **Configured Destination Verified:** `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` must be present in environment variables / gitignored `.env`. Never publish to an unconfigured destination.
2. **Quality Gate (`PASS` Required):** `drafts/<slug>/review.md` must record `Status: PASS`; `lint_human_writing.py`, `rtl_format_check.py`, balanced Telegram HTML validation, and character limits (`<= 1,024` with media, `<= 4,096` text-only) must all pass.
3. **Duplicate Prevention:** `scripts/autonomous_ops.py` blocks publishing if the slug, content SHA-256, canonical source URL, or title similarity (`>= 0.55` Jaccard) matches any previously published post in `state/topic_history.json`.
4. **Anti-Flood & Cooldown Protection:** At most **1 post per 2-hour cycle** (`min_cooldown_seconds: 6300`). After an outage or restart, the scheduler recovers safely by publishing at most one post and resetting the 2-hour interval.
5. **No Test Leakage:** Slugs starting with `_test_` are strictly blocked from calling the production Telegram Bot API.
6. **Timeout Safety:** If a Telegram API request times out or fails with an ambiguous network error, `publish_telegram.py` records `uncertain_delivery` in `state/scheduler_state.json` and **refuses blind retry** until delivery state is verified.
7. **Full Archival & Audit Trail:** Every autonomous publish computes a SHA-256 manifest, writes `manifest.json` and `approval.json` (`approved_by: "autonomous-policy"`), archives to `published/<slug>/`, appends `message_id` to `logs/publication_history.jsonl`, updates `state/topic_history.json`, and updates `logs/daily_summaries/YYYY-MM-DD.md`.

---

## 2. Mode B: Manual Approval Mode (Optional Override)

When the owner explicitly requests manual review before publishing (or disables `autonomous_publishing_enabled` in `config/autonomous_config.json`), use:
- `publish_telegram.py --prepare-approval drafts/<slug>` (locks SHA-256 manifest in `approved/<slug>/`)
- Present all 10 approval items and wait for explicit approval (never treat *"looks good"*, *"continue"*, or *"fix this"* as approval).
- Publish only after updating `approval.json` via `publish_telegram.py --publish approved/<slug>`.

---

## 3. Secret Hygiene

- Credentials (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`) must **never** be hardcoded in scripts, skills, logs, or git-tracked files. Load strictly from environment variables or gitignored `.env`.
