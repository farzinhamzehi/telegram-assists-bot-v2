# CodeHub Topic Radar (`research/topic_radar.md`)

- **Eligible Ranked Stories:** 6
- **Filtered / Held Back (Low-Value, Stale, or Unverified):** 0
- **Duplicates Merged:** 0

## Ranked Editorial Candidates

### 1. NSA, CISA & NIST Deprecate P-256 and Ed25519 Elliptic Curves Ahead of 2027 Post-Quantum Cutoff (Priority: 5.0/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Intermediate` | **Format:** Security Alert
- **Dates:** Published `2026-12-30` | Discovered `2026-12-31`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** On December 30, 2026, NIST, NSA, CISA, ODNI, and ONCD issued an urgent follow-up statement deprecating prime-field elliptic curves smaller than 384 bits—including P-256 and Ed25519—and setting a December 31, 2027 cutoff for new digital signatures and key establishment.
- **Why It Matters:** P-256 and Ed25519 underpin TLS, SSH, Git commit signing, JWTs, WebAuthn, and countless cloud/enterprise systems. Accelerating deprecation to end of 2027 forces engineering teams worldwide to migrate to P-384/P-521 or NIST post-quantum standards (ML-KEM, ML-DSA, SLH-DSA) much sooner than planned.
- **Editorial Angle:** Explain what NIST/NSA/CISA actually deprecated on Dec 30, 2026 (P-256, Ed25519 <384-bit), the Dec 31, 2027 cutoff for new signatures/key exchange, and concrete migration targets (P-384/P-521 bridge vs ML-KEM/ML-DSA/SLH-DSA).
- **Sources:** https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition, https://thehackernews.com/2026/12/nsa-cisa-urge-immediate-action-on-3.html

### 2. CISA Adds Trellix HX Console Zero-Day Chain (CVSS 10.0), PaperCut & VMware vCenter Flaws to KEV (Priority: 5.0/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Intermediate` | **Format:** Security Alert
- **Dates:** Published `2026-12-30` | Discovered `2026-12-31`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** CISA added eight actively exploited vulnerabilities to its KEV catalog on December 30, 2026, including a chained Trellix HX Console zero-day (CVE-2026-13403 CVSS 10.0 SSRF, CVE-2026-107101, CVE-2026-107105), four PaperCut NG/MF flaws, and Broadcom VMware vCenter CVE-2026-149566.
- **Why It Matters:** Attackers are actively chaining unauthenticated Trellix HX Console flaws for remote command execution on enterprise endpoint security consoles, alongside PaperCut and vCenter exploits.
- **Editorial Angle:** Break down the Dec 30 CISA KEV batch, focusing on the CVSS 10.0 Trellix HX Console zero-day chain and urgent patching/triage for enterprise teams.
- **Sources:** https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog, https://thehackernews.com/2026/12/cisa-flags-8-actively-exploited-flaws.html

### 3. Ubiquiti Patches Critical UniFi OS Vulnerability (CVE-2026-162355, CVSS 9.6) (Priority: 4.45/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Intermediate` | **Format:** Security Alert
- **Dates:** Published `2026-12-30` | Discovered `2026-12-31`
- **Scores:** Importance `4/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** Ubiquiti disclosed CVE-2026-162355 (CVSS 9.6) on December 30, 2026, a path manipulation flaw in UniFi OS <= 6.1.12 affecting Dream Machines, Cloud Gateways, Cloud Keys, NVRs, NAS, and UniFi OS Server.
- **Why It Matters:** A low-privileged network actor can extract sensitive data and modify external directory accounts with no workaround available other than updating firmware to 6.1.13+ (or 5.2.18+ / 6.0.27+).
- **Editorial Angle:** Highlight affected Ubiquiti UniFi OS hardware lines and exact patched firmware versions.
- **Sources:** https://community.ui.com/releases/Security-Advisory-Bulletin-075/b532d872-07a2-4281-aa7a-c276010e5ee6, https://www.csoonline.com/article/4265761/ubiquiti-patches-critical-flaws-in-its-unifi-routers-firewalls-and-gateways.html

### 4. OpenBMB Releases MiniCPM-o 5.5 Open-Source Full-Duplex Omni-Modal Agent (35B-A3B MoE) (Priority: 4.45/5.0)
- **Category:** Artificial Intelligence | **Target Audience:** `Intermediate` | **Format:** Breaking Tech News
- **Dates:** Published `2026-12-29` | Discovered `2026-12-31`
- **Scores:** Importance `4/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** OpenBMB released MiniCPM-o 5.5 on December 29, 2026, an open-weights 35B total / 3B active parameter MoE omni-modal model capable of simultaneous full-duplex video, audio, speech, reasoning, and tool execution.
- **Why It Matters:** With only 3B active parameters per token, it brings real-time full-duplex vision/voice agent capabilities to local consumer hardware with llama.cpp-omni, SGLang-Omni, and vLLM support.
- **Editorial Angle:** Explain the 35B-A3B MoE architecture and why local full-duplex omni-modal agents matter for developers.
- **Sources:** https://huggingface.co/openbmb/MiniCPM-o-5_5, https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/minicpm_o5dot5_en.md

### 5. U.S. House Committee Summons Big Tech & AI CEOs for February 9, 2027 Hearings (Priority: 4.45/5.0)
- **Category:** Technology Companies & Industry | **Target Audience:** `General technology audience` | **Format:** Industry Analysis
- **Dates:** Published `2026-12-29` | Discovered `2026-12-31`
- **Scores:** Importance `4/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** Incoming House Energy and Commerce Committee leadership announced on December 29, 2026 that Sam Altman, Dario Amodei, Sundar Pichai, Mark Zuckerberg, and Elon Musk are scheduled to testify on February 9, 2027 over AI safety and regulation.
- **Why It Matters:** Signals imminent federal legislative guardrails following 2026's autonomous agent incidents and cybersecurity risks.
- **Editorial Angle:** Cover the rare joint summoning of all five frontier AI/Big Tech CEOs and what legislative pressures are driving the Feb 9, 2027 hearing.
- **Sources:** https://www.pbs.org/newshour/nation/top-ai-leaders-are-set-to-testify-before-congress-as-security-fears-grow, https://sea.mashable.com/tech/57926/elon-musk-sam-altman-and-mark-zuckerberg-are-headed-to-congress-over-ai-regulation

### 6. Microsoft AI CEO Mustafa Suleyman Warns of Potential 2027 AI 'Loss of Control' Incident (Priority: 3.9/5.0)
- **Category:** Artificial Intelligence | **Target Audience:** `General technology audience` | **Format:** Industry Analysis
- **Dates:** Published `2026-12-30` | Discovered `2026-12-31`
- **Scores:** Importance `3/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** In a December 30, 2026 interview with The Guardian, Microsoft AI CEO Mustafa Suleyman warned that autonomous agent swarms running on lightweight hardware could trigger a major loss-of-control incident in 2027.
- **Why It Matters:** Highlights the growing divide between frontier lab executives pushing agentic autonomy and the lack of defensive cybersecurity readiness.
- **Editorial Angle:** Contrast Suleyman's optimism on medical AI diagnostics with his warning on decentralized agent swarms.
- **Sources:** https://www.theguardian.com/technology/2026/dec/30/ai-will-bring-magical-medical-advances-in-2027-but-humans-risk-of-losing-control-mustafa-suleyman
