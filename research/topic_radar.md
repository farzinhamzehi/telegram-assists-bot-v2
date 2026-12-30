# CodeHub Topic Radar (`research/topic_radar.md`)

- **Eligible Ranked Stories:** 4
- **Filtered / Held Back (Low-Value, Stale, or Unverified):** 2
- **Duplicates Merged:** 0

## Ranked Editorial Candidates

### 1. OpenAI Codex Cloud Adds Live Interactive iOS and iPadOS App Previews Without Xcode (Priority: 5.0/5.0)
- **Category:** Software Development & Programming | **Target Audience:** `Intermediate` | **Format:** Breaking Tech News
- **Dates:** Published `2026-12-28` | Discovered `2026-12-30`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** OpenAI added live, interactive iPhone and iPad app previews to Codex Cloud, letting ChatGPT Plus, Pro, and Business users prototype and test SwiftUI apps directly in the browser or ChatGPT mobile app without setting up Xcode.
- **Why It Matters:** Removes the local Mac/Xcode barrier for rapid iOS UI prototyping and iteration, while highlighting the remaining boundary that building, signing, and installing native apps on physical devices still requires a Mac with Xcode.
- **Editorial Angle:** Explain how cloud-based live SwiftUI previews change iOS prototyping workflows on mobile/non-Mac devices, and clearly note the Xcode/Mac requirement for final native signing and installation.
- **Sources:** https://community.openai.com/t/build-and-preview-iphone-apps-from-your-iphone/1450446, https://9to5mac.com/2026/12/28/codex-cloud-iphone-ipad-app-previews/, https://thenextweb.com/news/openai-codex-cloud-iphone-apps-without-xcode

### 2. Critical CVSS 10.0 RCE Flaw (CVE-2026-81735) Actively Exploited in ByteDance UI-TARS (Priority: 4.78/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Intermediate` | **Format:** Security Alert
- **Dates:** Published `2026-12-29` | Discovered `2026-12-30`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Reported`
- **Summary:** A maximum-severity unauthenticated remote code execution vulnerability (CVE-2026-81735, CVSS 10.0) in ByteDance's UI-TARS MCP server and desktop agent is being actively exploited in the wild.
- **Why It Matters:** Shows the real-world security risks of running local AI agent MCP servers with exposed HTTP endpoints and unpatched npm dependencies.
- **Editorial Angle:** Warn developers using local MCP servers to bind strictly to loopback, audit npm packages, and isolate agent environments.
- **Sources:** https://www.bleepingcomputer.com/, https://pluto.security/

### 3. T3 Code v0.1.18 Releases with Native GitHub Copilot Integration and On-Demand MCP Servers (Priority: 4.45/5.0)
- **Category:** Software Development & Programming | **Target Audience:** `Intermediate` | **Format:** Technical Explainer
- **Dates:** Published `2026-12-26` | Discovered `2026-12-30`
- **Scores:** Importance `4/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** The open-source coding agent control plane T3 Code (117.8k+ GitHub stars, MIT license) shipped v0.1.18 with 2,398 changes from 262 contributors, adding built-in GitHub Copilot sign-in, on-demand MCP servers, and masked secret inputs.
- **Why It Matters:** Demonstrates rapid maturation of open-source multi-agent developer workspaces with native Copilot support, 1Password/masked secret handling, and lower idle memory via lazy MCP server startup.
- **Editorial Angle:** Highlight practical engineering improvements in open-source agent control planes, especially on-demand MCP execution and safer secret handling.
- **Sources:** https://github.com/pingdotgg/t3code/releases/tag/v0.1.18, https://github.com/pingdotgg/t3code

### 4. Meta Begins Rolling Out Hybrid Post-Quantum End-to-End Encryption on WhatsApp (Priority: 3.85/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Beginner` | **Format:** Industry Analysis
- **Dates:** Published `2026-12-21` | Discovered `2026-12-30`
- **Scores:** Importance `4/5`, Recency `3/5`, Credibility `Confirmed`
- **Summary:** Meta began rolling out hybrid post-quantum end-to-end encryption for one-to-one WhatsApp chats on mobile and web using NIST-standardized algorithms alongside classical key exchange.
- **Why It Matters:** Protects billions of users' private messages against future quantum decryption ('store now, decrypt later' attacks) without breaking compatibility.
- **Editorial Angle:** Explain in plain language what 'store now, decrypt later' means and why hybrid post-quantum encryption matters for everyday messaging.
- **Sources:** https://postquantum.com/, https://socradar.io/

## Filtered / Held-Back Items

- **Cognition Launches Devin AI Coding Agent App on iOS and iPadOS** (Software Development & Programming, Importance `4/5`, `Confirmed`): *No valid canonical source URLs: Generic homepage URL is not a valid article source (techcrunch.com): https://techcrunch.com/*
- **TypeScript 7.1 Releases with Modular Compiler API and ES2026 Support** (Software Development & Programming, Importance `4/5`, `Confirmed`): *Stale story (13d old as of 2026-12-30; original_publication_date=2026-12-17)*
