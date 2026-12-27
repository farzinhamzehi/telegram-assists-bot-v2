# Research Notes: `2026-12-26_fursonek-smooth-rust-win11`

## Metadata
- **Topic:** Smooth — Native Rust Desktop Shell Replacement for Windows 11 (`fursonek/smooth`)
- **Domain:** Software Development (Open Source / Systems Programming / Rust / Developer Tooling)
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`
- **Repository Created:** 2026-12-24 (`2026-12-24T22:29:12Z`)
- **Latest Release:** `v0.5.0` published 2026-12-25 (`2026-12-25T22:44:03Z`)
- **Last Checked:** 2026-12-26 (`15:57 UTC`)

## Primary Sources
1. Official GitHub Repository: `https://github.com/fursonek/smooth`
2. Latest Release (`v0.5.0`): `https://github.com/fursonek/smooth/releases/tag/v0.5.0`
3. README (`main`): `https://raw.githubusercontent.com/fursonek/smooth/main/README.md`

## Verified Facts (from GitHub API & README)
- **Stars & Forks (live API at 2026-12-26 15:57 UTC):** `5,318` stars, `519` forks — crossed 5,300 stars in less than 42 hours since creation.
- **Language:** `Rust`.
- **License:** `GPL-3.0`.
- **Binary size (`v0.5.0` asset):** `smooth.exe` is `3,563,520` bytes (~3.4 MB).
- **Architecture:** Single native executable drawn by the Windows compositor itself — no Electron, no browser engine, no background service, no account required.
- **Core features:**
  - Floating glass-island bar replacing taskbar, Start menu, `Alt+Tab` window switcher, and quick settings.
  - Central dynamic "pill" showing live music waveform, timer, calendar event, notifications, mic/camera status, and login codes.
  - Built-in clipboard history (`Win+V`) with text, links, colors, files, images, and screenshot drop-in preview/annotation.
  - Start/search with app launching, Steam games, math, and quick prefixes (`timer`, `yt`, `gh`).
  - Native AI plan usage limit rings reading local data from `Claude Code`, `Codex`, `T3 Code`, or custom endpoints, plus agent status notifications for `T3 Code`.
  - Safe trial mode: `smooth --try` runs alongside the normal taskbar without altering it.
- **Maturity caveat:** Author explicitly marks `v0.5.0` as early ("young, so expect rough edges").

## Editorial Analysis (Separate from Facts)
- **Why it matters:** Shows strong developer demand for fast, lightweight native Rust desktop software without Electron bloat, while integrating developer-native touches (GitHub activity and AI coding-agent usage limits).
- **Practical takeaway:** Developers curious to test it should run `smooth --try` first before letting it replace their default Windows 11 taskbar.
