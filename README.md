# CodeHub Content Operating System

An Antigravity-native content research, writing, visual production, quality review, and human-approved Telegram publishing workspace for **CodeHub** (`@codeeehub`).

## Quick Start

1. Open `/home/desktop2/projects/telegram-assists-bot` in Antigravity.
2. Ask directly, for example:
   - `"Find the most important technology and AI developments today and prepare the best CodeHub posts."`
   - `"Run topic-discovery across AI, big tech, and hardware and show me the top 3 ranked stories."`
3. Review the **10-item approval package** presented by the agent.
4. Reply with explicit approval (e.g., `"Approved to publish to @codeeehub"`) only when ready.

## Telegram Publishing Setup (Required Before Live Publish)

No bot tokens or chat IDs are stored in this repository. Before publishing live:
1. Ensure your Telegram bot is added to `@codeeehub` as an **Administrator** with **Post Messages** permission.
2. Create a gitignored `.env` file in the project root (or export in your shell):
   ```bash
   TELEGRAM_BOT_TOKEN="<your-bot-token>"
   TELEGRAM_CHAT_ID="@codeeehub"
   ```
3. Run `python3 scripts/validate_workspace.py` to verify workspace health.

## Workspace Layout

- `AGENTS.md` — Always-loaded Antigravity rules & workflow summary.
- `CHANNEL_GUIDELINES.md` — Brand identity, audience rules, Persian writing & media standards.
- `EDITORIAL_MIX.md` — 9-pillar balance & anti-repetition rules.
- `APPROVAL_POLICY.md` — Human-in-the-loop contract & SHA-256 version lock.
- `analysis/CHANNEL_ANALYSIS.md` — Evidence-backed historical analysis (2023–2026).
- `.agents/skills/` — 9 specialized Antigravity skills (`topic-discovery`, `human-writing`, etc.) + `rank_topics.py`, `lint_human_writing.py`, `publish_telegram.py`.
- `templates/` — 14 post templates.
- `research/`, `drafts/`, `approved/`, `published/`, `media/`, `logs/` — Content lifecycle folders.
