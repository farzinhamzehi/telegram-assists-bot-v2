---
name: telegram-approval-publishing
description: >-
  Use this skill to validate and publish CodeHub posts safely to Telegram via
  Bot API in either Autonomous Mode (--auto-publish) or Manual Approval Mode
  (--prepare-approval / --publish), with SHA-256 manifests, duplicate guards,
  timeout safety, and full archival.
---

# Telegram Publishing (`telegram-approval-publishing`)

## Mode A: Autonomous 24/7 Publishing (Active Default)
Authorized by `APPROVAL_POLICY.md` and `config/autonomous_config.json` for scheduled 2-hour runs:

1. Ensure `drafts/<slug>/` contains `meta.json`, `post.html`, and `review.md` (`Status: PASS`).
2. Run:
   ```bash
   python3 .agents/skills/telegram-approval-publishing/scripts/publish_telegram.py --auto-publish drafts/<slug>
   ```
3. The publisher automatically enforces:
   - Quality gate (`review.md` PASS, `lint_human_writing.py`, `rtl_format_check.py`, balanced HTML, Telegram length caps).
   - Duplicate prevention (`slug`, `sha256`, canonical source URLs, title similarity) against `state/topic_history.json`.
   - Cooldown & anti-flood guard (`state/scheduler_state.json`).
   - Production test-slug guard (blocks `_test_*` from hitting real Telegram API).
   - Timeout safety (records `uncertain_timeout` and blocks blind retry).
   - Archival to `published/<slug>/`, logging `message_id` to `logs/publication_history.jsonl`, updating `state/topic_history.json`, and refreshing `logs/daily_summaries/YYYY-MM-DD.md`.

## Mode B: Manual Approval Mode (When Requested Interactively)
1. Lock draft: `python3 .agents/skills/telegram-approval-publishing/scripts/publish_telegram.py --prepare-approval drafts/<slug>`
2. Present all 10 approval items and wait for explicit human approval.
3. Update `approved/<slug>/approval.json` and run:
   `python3 .agents/skills/telegram-approval-publishing/scripts/publish_telegram.py --publish approved/<slug>`
4. Archive `approved/<slug>/` to `published/<slug>/`.
