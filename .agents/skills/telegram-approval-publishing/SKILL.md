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
Authorized by `APPROVAL_POLICY.md` and `config/autonomous_config.json` for scheduled 1-hour runs:

1. Run `python3 .agents/skills/telegram-approval-publishing/scripts/publish_telegram.py --preflight drafts/<slug>` to validate every gate without mutating state, then ensure `drafts/<slug>/review.md` explicitly records `**Status:** \`PASS\``.
2. Run:
   ```bash
   python3 .agents/skills/telegram-approval-publishing/scripts/publish_telegram.py --auto-publish drafts/<slug>
   ```
3. The publisher automatically enforces:
   - Full quality gate (`review.md` PASS, canonical `meta.json`, URL quality, PNG/JPG media magic bytes under `media/`, `lint_human_writing.py`, `rtl_format_check.py` including zero ZWNJ inside hashtags, balanced HTML & unescaped angle brackets, exact footer, 3–5 hashtags, UTF-16 + editorial caps `<= 750` / `<= 900` with `<pre>`).
   - Duplicate prevention (`slug`, `sha256`, canonical source URLs preserving `?id=`, CVE IDs, title similarity) against `state/topic_history.json` (merging `meta.json` + `post.html` URLs).
   - Cooldown & anti-flood guard (`state/scheduler_state.json`; does not clobber active locks on `skipped_cooldown`).
   - Production test-slug guard (blocks `_test_*` from hitting real Telegram API on both `--auto-publish` and `--publish`).
   - Timeout safety (distinguishes deterministic HTTP 4xx `HTTPError` from real timeouts/ambiguous 5xx; records `uncertain_timeout` only on ambiguous failures).
   - Archival to `published/<slug>/`, deduplicated logging to `logs/publication_history.jsonl`, updating `state/topic_history.json`, and refreshing `logs/daily_summaries/YYYY-MM-DD.md`.

## Mode B: Manual Approval Mode (When Requested Interactively)
1. Lock draft: `python3 .agents/skills/telegram-approval-publishing/scripts/publish_telegram.py --prepare-approval drafts/<slug>`
2. Present all 10 approval items and wait for explicit human approval.
3. Update `approved/<slug>/approval.json` and run:
   `python3 .agents/skills/telegram-approval-publishing/scripts/publish_telegram.py --publish approved/<slug>`
4. Archive `approved/<slug>/` to `published/<slug>/`.
