# Research Notes: Anthropic OSS Scanner Early Results & `curl` Maintainer Reality Check

- **Slug:** `2026-12-26_anthropic-oss-scanner-results`
- **Primary Domain:** Software Development (Secondary: Cybersecurity & Privacy)
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`
- **Original Publication Date (Primary):** 2026-12-22 (Anthropic Frontier Red Team)
- **Related Primary Source Date:** 2026-11-18 (Daniel Stenberg / `curl`)
- **Reporting Period Covered:** October 2026 launch through December 15, 2026

## Primary Sources (Verified HTTP 200)
1. **Anthropic Frontier Red Team:** `https://www.anthropic.com/research/oss-scanner-dec-2026` — *"OSS Scanner: Early results and updates"* (Published Dec 22, 2026; authors: Milad Nasr, Sam Barani, Punit Shah, Nicholas Carlini)
2. **Daniel Stenberg (`curl`):** `https://daniel.haxx.se/blog/2026/11/18/curl-on-oss-scanner/` — *"curl on OSS-Scanner"* (Published Nov 18, 2026)

## Verified Facts (Directly From Primary Sources)
- **Program scope:** Anthropic released **OSS Scanner** in October 2026 as a free, opt-in automated service inspired by OSS-Fuzz that uses frontier Claude models to find vulnerabilities in open-source repositories and suggest patches.
- **Scale by December 15, 2026:** **594** open-source projects enrolled.
- **Total reports sent:** **85,077** automated reports by December 15, 2026.
- **Fix rate:** Maintainers patched **21,337** scanner-reported issues (**25%** overall).
- **High/critical severity:** Of **12,253** reports (14% of total) rated high or critical by Anthropic, maintainers patched **4,378** (**36%**).
- **New features announced Dec 22, 2026:** GitHub Security Advisory reporting and alerts about risks in dependencies.
- **`curl` real-world sample (Nov 5, 2026 email):** Daniel Stenberg received **45** claimed security vulnerabilities (1 medium, 44 low) plus **23** ordinary bugs in a single automated tarball with markdown reports, reproducers, and suggested patches.
- **`curl` verdict (secondary coverage of Daniel Stenberg's follow-up triage):** 5 confirmed real low-severity security vulnerabilities, 36 real non-security bugs, 3 not bugs, and 1 wrong report. Stenberg wrote on his blog: *"these reports have high quality, but are way too eager to call them vulnerabilities."*

## Analysis (Separated From Facts)
- **Signal vs. triage burden:** Automated AI scanners dramatically expand vulnerability discovery for small OSS projects, but without aggressive severity calibration they shift review labor onto already stretched maintainers.
- **Why it matters for developers:** If you maintain open-source packages or integrate AI code scanners into CI/CD, plan a triage layer and clear severity definitions before turning automated reports straight into security advisories or bug tracker spam.
