# CodeHub Publishing & Safety Policy (`APPROVAL_POLICY.md`)

> **Active Production Mode:** **Autonomous 24/7 Publishing (Every 4 Hours)** — explicitly authorized by the channel owner on `2026-12-24` (`config/autonomous_config.json`).

---

## 1. Mode A: Autonomous 24/7 Publishing (Active Default)

Scheduled runs executed under `.agents/skills/autonomous-pipeline/SKILL.md` publish automatically to `@codeeehub` via `publish_telegram.py --auto-publish drafts/<slug>` **without waiting for manual approval**, provided **every** automated gate passes:

1. **Configured Destination Verified:** `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` must be present in environment variables / gitignored `.env`. Never publish to an unconfigured destination.
2. **Quality Gate (`PASS` Required):** `drafts/<slug>/review.md` must record `Status: PASS`; `publish_telegram.py --preflight` (canonical schema, canonical `sources`, no generic news homepages/shorteners, PNG/JPG media integrity under `media/`, `lint_human_writing.py`, `rtl_format_check.py` including zero ZWNJ inside hashtags, balanced HTML, exact footer, 3–5 hashtags, UTF-16 + editorial caps `<= 750` / `<= 900` with `<pre>`) must all pass.
3. **Duplicate Prevention:** `scripts/autonomous_ops.py` blocks publishing if the slug, content SHA-256, canonical source URL (preserving `?id=` query params, `.removeprefix("www.")`), CVE ID (unless a material follow-up/patch), or title similarity (`>= 0.55` Jaccard) matches any previously published post in `state/topic_history.json` (which merges `meta.json` and `post.html` URLs).
4. **Anti-Flood & Single-Writer Lock Protection:** At most **1 post per 4-hour cycle** (`min_cooldown_seconds: 12600`). Run autonomous publishing from **one canonical checkout** (or set shared `CODEHUB_STATE_DIR`) so separate git worktrees cannot bypass cooldowns via split `state/scheduler_state.json` files. After an outage or restart, the scheduler recovers safely by publishing at most one post and resetting the 4-hour interval.
5. **No Test Leakage:** Slugs starting with `_test_` are strictly blocked from calling the production Telegram Bot API (in both `--auto-publish` and manual `--publish`).
6. **Timeout Safety:** Real network timeouts and ambiguous 5xx responses without JSON confirmation record `uncertain_delivery` in `state/scheduler_state.json` and **refuse blind retry** until delivery state is verified. Deterministic HTTP 4xx API rejections (`HTTPError` with Telegram JSON error body) fail cleanly without freezing the scheduler.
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
