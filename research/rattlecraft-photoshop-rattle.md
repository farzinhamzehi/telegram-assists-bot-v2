# Research: RattleCraft — Open-Source Layered Photo Editor with Rust, Anthropic Rattle & AnTT Proofs

- **Topic:** RattleCraft (`codejunkie99/rattlecraft`) — Open-source layered photo editor inspired by Photoshop, built with Rust, Anthropic's Rattle language core, AnTT formal proofs, and Rune GPU UI
- **Category:** Software Development & Programming / Artificial Intelligence
- **Target Audience:** `Intermediate`
- **Credibility Status:** `Confirmed` (core repo, features, 244 AnTT theorems, and 571 ms / 234 MB PSD benchmark); `Reported` (viral social-media claims of "5 hours / 24% quota / Opus 5.6" and "~41 MB" package size)
- **Event / Release Date:** 2026-12-21 (repo created `2026-12-21T20:09:17Z`, benchmarks measured `2026-12-22`)
- **Research Date:** 2026-12-25

## Verified Facts Table

| Claim | Primary Source URL | Cross-Check / Context |
| :--- | :--- | :--- |
| Repo `codejunkie99/rattlecraft` created Dec 21, 2026, Apache-2.0, Rust + Rattle core | https://github.com/codejunkie99/rattlecraft | GitHub API: 208 stars, 26 forks, updated 2026-12-25 |
| Supports PSD/PSB, layers, masks, smart objects, 54 tools, Camera Raw, Liquify, timeline, 3D, MCP server (1,007 commands) | https://raw.githubusercontent.com/codejunkie99/rattlecraft/main/README.md | Matches `themenonlab.blog` & `trendshift.io` |
| 234,400,525-byte (~234 MB), 3840x2160, 20-layer PSD opened in median 571 ms (~0.57s, range 528–1,107 ms) on 4-thread Xeon VM without GPU | https://raw.githubusercontent.com/codejunkie99/rattlecraft/main/docs/BENCHMARK.md | Explicit caveat: no direct Photoshop comparison run yet (Photoshop doesn't run on Linux) |
| 244 formally verified theorems checked with Anthropic's `antt` (covering integer/format/color/history formulas, not the entire program) | https://raw.githubusercontent.com/codejunkie99/rattlecraft/main/docs/studio5/verification.md | Confirmed in `README.md` and `docs/studio5/verification.md` |
| Anthropic Rattle & AnTT are an experimental, unmaintained research preview for formal verification | https://github.com/anthropics/rattle (via web search) | Confirmed across multiple tech sources (Help Net Security, The Next Web) |
| "5 hours", "24% quota", "Opus 5.6", "~41 MB" | Viral social posts (forwarded tip) & `themenonlab.blog` | Commit history shows Claude Code branch (`claude/focused-einstein-o6czh8`); exact 5h/24% figures are `Reported` (not documented in the GitHub repo itself) |

## Technical & Editorial Analysis (Separated from Facts)

- Why this matters to developers: Instead of just being another "AI built a clone in 5 hours" viral post, RattleCraft is a concrete early showcase of **Anthropic's Rattle** language and **AnTT** formal proof checker applied to a complex domain (244 theorems over color math, rasterization, and PSD/PNG/BMP format bounds), paired with an **MCP server** (1,007 commands) so AI agents can drive the editor programmatically.
- Caveats that must be stated honestly:
  1. `BENCHMARK.md` notes no head-to-head run against Adobe Photoshop was performed.
  2. `README.md` notes UI tests ran headless without a real display, pen, or printer, and some Photoshop parity features are partial.
  3. Formal proofs cover core mathematical formulas, not the entire application.
  4. The "5 hours / 24% quota with Opus 5.6" claim comes from social-media/viral reports rather than verifiable telemetry in the repository.
