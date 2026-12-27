# Research Brief: Skyfall — Local-First macOS Computer-Use Agent

- **Slug:** `2026-12-27_skyfall-local-macos-agent`
- **Domain:** Artificial Intelligence (On-Device Agents / Open Source)
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`
- **Event Date / Repo Created:** 2026-12-19 (`created_at: 2026-12-19T22:45:06Z`)
- **Latest Update Verified:** 2026-12-26 (`pushed_at: 2026-12-26T11:07:19Z`)
- **Research Date:** 2026-12-27

## Primary Sources
1. Official GitHub Repository: https://github.com/PycKamil/skyfall
2. LiteRT-LM Runtime: https://github.com/google-ai-edge/LiteRT-LM

## Verified Facts (Directly from GitHub API & README)
- Repository: `PycKamil/skyfall`, **3,115 stars**, **236 forks**, written in **Swift 6**, licensed under **MIT / Apache-2.0**.
- Purpose: Local-first macOS computer-use agent that lives in the menu bar, reads the screen, plans locally, and proposes or executes actions without sending data to the cloud.
- Runtime & Model: Runs a **~3.2 GB** `Gemma 4 E2B` Core AI model on the **Apple Neural Engine (ANE)** via Google's **LiteRT-LM** and Apple Core AI SDK. Optional on-device speech input uses Parakeet TDT (~500 MB) with Silero VAD or Apple's `SpeechAnalyzer`.
- Privacy by Design: Screen frames, prompts, transcripts, and action logs stay strictly on the Mac. No API keys, no hosted model calls, rejects non-loopback inference endpoints.
- Execution Loop (Decision Cascade): Instant rules -> Gemma selecting action type -> Gemma choosing UI element via macOS Accessibility tree -> vision grounding on screenshot only when controls aren't exposed in the accessibility tree.
- Safety Controls: Asks before acting in each app (`Allow Once`, `Always Allow`, `Just Show Me`), confirms irreversible actions, and provides a global stop shortcut.
- Requirements & Caveats: **Alpha software** built on nightly builds of LiteRT-LM and Apple Core AI. Requires **Apple Silicon** Mac and **macOS 27 or later**. Installable via Homebrew (`brew install --cask skyfall`) or release build.

## Analysis (Why It Matters)
- Most computer-use agents stream continuous desktop screenshots to cloud APIs, raising major privacy concerns and recurring API costs.
- Skyfall shows a practical local-first pattern: combining structured Accessibility tree parsing with a compact fine-tuned multimodal model on the Apple Neural Engine, leaving GPU/CPU headroom and keeping sensitive screen data on-device.
- Still early alpha (nightly dependencies, macOS 27+), so developers should test with `Just Show Me` mode rather than granting unrestricted control.
