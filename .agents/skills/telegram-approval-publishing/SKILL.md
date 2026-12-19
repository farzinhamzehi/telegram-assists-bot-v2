---
name: telegram-approval-publishing
description: >-
  Use this skill to prepare the 10-item CodeHub approval package, lock the
  exact post version with a SHA-256 manifest, enforce explicit human approval,
  publish safely to Telegram via Bot API, and archive publication history.
---

# Telegram Approval & Publishing

> **Critical Rule:** Never publish without explicit human approval for the exact presented version. Non-approval phrases (*"Looks good"*, *"Continue"*, *"Fix this"*, *"Prepare the next one"*) NEVER authorize publishing.

## Steps
1. **Prepare Approval Package:** Run:
   `python3 .agents/skills/telegram-approval-publishing/scripts/publish_telegram.py --prepare-approval drafts/<slug>`
   This creates `approved/<slug>/` with `manifest.json` (including the live SHA-256 content+media hash) and `approval.json` (`"approved": false`).
2. **Present All 10 Required Items to the User:**
   1) Post title, 2) Post category, 3) Target audience, 4) Complete final Telegram text + rendered char count, 5) All images/videos, 6) Sources & references, 7) Quality review summary (`review.md`), 8) Final Telegram preview, 9) Intended destination (`@codeeehub` / `TELEGRAM_CHAT_ID`), 10) Intended action (`sendPhoto` / `sendMessage` / `sendVideo` / `sendMediaGroup`).
3. **Wait for Explicit Approval:** Stop and wait. If the user requests any edit, update `drafts/<slug>/`, re-run `quality-review`, regenerate `approved/<slug>/manifest.json`, and request approval again.
4. **Record Explicit Approval & Publish:** Only after explicit approval for that exact version, update `approved/<slug>/approval.json` (`"approved": true`, `"approved_by"`, `"approved_at"`, `"sha256"` matching `manifest.json`) and run:
   `python3 .agents/skills/telegram-approval-publishing/scripts/publish_telegram.py --publish approved/<slug>`
   (Ensure `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` are set in environment variables—never hardcode them.)
5. **Timeout / Failure Safety:** If a request times out, **do NOT retry automatically**; ask the user to verify channel delivery first.
6. **Archive:** On verified `ok: true` with `message_id`, move `approved/<slug>/` to `published/<slug>/`.
