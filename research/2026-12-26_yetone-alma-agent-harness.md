# Research Notes: Alma (`yetone/alma`)

- **Slug:** `2026-12-26_yetone-alma-agent-harness`
- **Discovery Date:** 2026-12-26
- **Event / Release Date:** 2026-12-24 (repository created `2026-12-24T12:09:19Z`, latest push `2026-12-26T08:29:22Z`)
- **Domain:** Software Development (AI Agents & Open-Source Developer Tools)
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`

## Primary Sources
- GitHub Repository: https://github.com/yetone/alma
- Official Website: https://alma.now
- Related Runtime (`herdr`): https://herdr.dev

## Verified Facts (Directly Checked via GitHub API & README)
- **Stars / Forks (as of 2026-12-26T08:57Z):** 5,567 stars, 895 forks.
- **License:** MIT (bundled third-party code retains its own licenses).
- **Platforms:** macOS, Windows, Linux (desktop native via Go + vendored/patched Mygo), iOS/iPadOS (Swift 6, SwiftUI, TestFlight beta), and Android (Kotlin, Jetpack Compose, APK).
- **Backend / Architecture:** `alma-server` headless Node.js backend (REST + WebSocket, SQLite/Drizzle, AI SDK providers, channels, relay, push), plus an in-progress Go port in `server-go/`.
- **Core Capabilities:**
  - GUI client for `herdr`: displays every Claude Code, Codex, and pi agent session as a structured chat thread.
  - Highlights which agent needs user attention/input and lets developers reply from desktop or phone.
  - Standalone AI agent harness supporting major LLM providers, skills, MCP, a built-in browser, and local memory.
  - End-to-end encrypted relay (`relay-server/`) connecting mobile clients to a desktop instance.

## Analysis (Editorial Context — Separated from Facts)
- As developers increasingly run multiple CLI coding agents in parallel, raw terminal panes and tmux splits become hard to triage. Alma addresses the coordination bottleneck by surfacing only the sessions blocked on human input and extending approvals securely to mobile devices.
- Reaching 5,567 stars in roughly 48 hours indicates strong immediate demand for local-first, cross-platform orchestration UIs on top of terminal coding agents.

## Freshness & Verification
- Checked against `state/topic_history.json` via `autonomous_ops.py --check-duplicate`: `Unique topic`.
- No rumors or unverified claims included; stats and dates match GitHub API output directly.
