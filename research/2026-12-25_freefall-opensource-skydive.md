# Research Notes: `walidboulanouar/freefall`

- **Slug:** `2026-12-25_freefall-opensource-skydive`
- **Pillar / Domain:** Software Development & Programming (Trending GitHub Open-Source)
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`
- **Original Repo Creation Date:** `2026-12-15`
- **Latest Release Date:** `2026-12-23` (`v0.3.1`, pushed `2026-12-25`)
- **Discovery Date:** `2026-12-25`

## Primary Sources
1. GitHub Repository (canonical): `https://github.com/walidboulanouar/freefall`
2. GitHub Releases (`v0.3.1`): `https://github.com/walidboulanouar/freefall/releases`

## Verified Facts (Directly from GitHub API & README)
- Repository `walidboulanouar/freefall` reached **42,945 stars** and **7,170 forks** within 10 days of creation (`2026-12-15` to `2026-12-25`).
- Written in **Python** under the **MIT License**.
- Latest tagged release: **`v0.3.1`** (`2026-12-23T22:40:00Z`).
- Positioned by its author as *"The #1 open-source alternative to OpenAI Skydive. Talk, it clicks."*
- Works with any model provider: **OpenAI, Anthropic, Google Gemini, OpenRouter, or local models** running on the user's machine.
- Architecture: streams screen and voice, starts acting while the user is still speaking, and delegates quick judgments to a fast decision model so the larger model focuses on planning.
- Platform support: **macOS 14+ (Apple silicon only; Intel Macs not supported)**, plus **Windows (MSI preview)** and **Linux (AppImage preview)**.
- Security disclosure from README: builds include `SHA256SUMS`, SPDX SBOM (`freefall-sbom.spdx.json`), and build provenance attestations, though installers are not yet code-signed/notarized (ad-hoc signed on macOS, unsigned on Windows/Linux). Official one-line installer verifies SHA-256 before removing quarantine.

## Editorial Analysis (Why It Matters)
- OpenAI launched Skydive inside ChatGPT Desktop days earlier (`2026-12-19`, already covered on CodeHub).
- Within a week, an MIT-licensed, model-agnostic alternative surged past 42.9K stars, demonstrating the speed of open-source convergence around real-time voice+screen computer-use agents.
- The two-tier routing (fast decision model + planner model) and local-model compatibility make it practically relevant for developers who want to avoid vendor lock-in.
