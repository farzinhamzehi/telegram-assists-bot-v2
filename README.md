# CodeHub Content Operating System

An autonomous & human-in-the-loop Persian **Technology & AI Intelligence** content research, writing, RTL formatting, visual production, quality review, and Telegram publishing workspace for **CodeHub** (`@codeeehub`).

## Quick Start

1. Clone this repository and open it in Antigravity (or your agentic IDE).
2. Copy `.env.example` to `.env` and fill in your Telegram credentials:
   ```bash
   cp .env.example .env
   ```
3. Verify workspace health:
   ```bash
   python3 scripts/validate_workspace.py
   ```
4. Run the autonomous pipeline or ask the agent directly:
   - `"Run the autonomous CodeHub publishing cycle."`
   - `"Find the most important technology and AI developments today and prepare the best CodeHub posts."`

## Telegram Publishing Setup

No bot tokens or chat IDs are stored in this repository. Before publishing live:
1. Add your Telegram bot to `@codeeehub` as an **Administrator** with **Post Messages** permission.
2. Set `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` in your gitignored `.env` file (or export them in your shell).

## Workspace Layout

- `AGENTS.md` — Always-loaded editorial & operational rules and end-to-end workflow.
- `CHANNEL_GUIDELINES.md` — Brand identity, audience calibration, Persian writing & media standards.
- `EDITORIAL_MIX.md` — Domain balance & anti-repetition rules.
- `APPROVAL_POLICY.md` — Autonomous & manual publishing authorization policy and SHA-256 version lock.
- `analysis/CHANNEL_ANALYSIS.md` — Evidence-backed historical channel analysis (2023–2026).
- `.agents/skills/` — 11 specialized skills (`topic-discovery`, `content-planning`, `content-research`, `post-writing`, `human-writing`, `persian-rtl-formatting`, `visual-production`, `video-production`, `quality-review`, `telegram-approval-publishing`, `autonomous-pipeline`).
- `.agents/subagents/` — 5 reusable specialist subagent specs (`codehub-researcher`, `codehub-writer`, `codehub-editor-rtl`, `codehub-visuals`, `codehub-qa-publisher`).
- `scripts/` — Operational scripts (`autonomous_ops.py`, `codehub_daemon.py`, `validate_workspace.py`, `test_autonomous_system.py`).
- `templates/` — 14 Persian Telegram post templates.
- `config/`, `research/`, `drafts/`, `approved/`, `published/`, `media/`, `state/`, `logs/` — Configuration, content lifecycle, and state folders.
