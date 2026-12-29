# CodeHub Topic Radar (`research/topic_radar.md`)

- **Eligible Ranked Stories:** 4
- **Filtered / Held Back (Low-Value, Stale, or Unverified):** 1
- **Duplicates Merged:** 0

## Ranked Editorial Candidates

### 1. CISA Adds Critical SonicWall SMA1000 Auth Bypass (CVE-2026-152654) to KEV Catalog After Active Exploitation (Priority: 5.0/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Advanced` | **Format:** Security Alert
- **Dates:** Published `2026-12-28` | Discovered `2026-12-29`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** CISA added CVE-2026-152654 (CVSS 9.8), an unauthenticated REST API authentication bypass in SonicWall SMA 1000 Series appliances (6210, 7210, 8200v), to its Known Exploited Vulnerabilities catalog on December 28, 2026.
- **Why It Matters:** Perimeter VPN/access appliances are prime initial-access targets for ransomware and espionage groups; exposed management ports allow full config read/modify and potential OS takeover if SSH is reachable.
- **Editorial Angle:** Technical breakdown of the CWE-288 REST API bypass on port 8443, affected firmware 12.4.3-03670 and older, upgrade path to 12.4.3-04052+, and compromise hunting steps.
- **Sources:** https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog, https://www.sonicwall.com/support/notices/product-notice-sma-1000-series-12-4-3-firmware-affected-by-vulnerability/kA1VN000002vTyb0AE

### 2. HaloPSA 'Halo2Shell' Unauthenticated RCE Exploit Chain Forces Cloud Shutdown and Urgent Self-Hosted Patching (Priority: 5.0/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Advanced` | **Format:** Security Alert
- **Dates:** Published `2026-12-27` | Discovered `2026-12-29`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** Security researcher Sean Bales publicly disclosed the Halo2Shell unauthenticated RCE chain on December 27, 2026, chaining SQL injection in /api/tickets with admin API key forgery and wkhtmltoimage execution to reach SYSTEM.
- **Why It Matters:** PSA platforms hold RMM and Microsoft 365 credentials for MSPs' downstream clients, making a single unauthenticated RCE a massive supply-chain risk.
- **Editorial Angle:** Explain the 3-step Halo2Shell exploit chain and why self-hosted MSP instances require immediate patching and firewall isolation.
- **Sources:** https://thehackernews.com/2026/12/halo-takes-its-entire-hosted-psa.html

### 3. Intel Secures Up to $22B in Non-Binding Commitments from ByteDance, Alibaba, and Tencent for Crescent Island (D270) AI Accelerators (Priority: 4.48/5.0)
- **Category:** Hardware & Computing | **Target Audience:** `Beginner` | **Format:** Industry Analysis
- **Dates:** Published `2026-12-22` | Discovered `2026-12-29`
- **Scores:** Importance `5/5`, Recency `4/5`, Credibility `Reported`
- **Summary:** Major Chinese tech firms (ByteDance, Alibaba, Tencent) reportedly gave non-binding commitments for over 2 million Intel Crescent Island (GPU D270) AI inference accelerators priced at $8,000–$11,000 per chip, using high-capacity LPDDR5X memory instead of HBM.
- **Why It Matters:** Shows how AI inference hardware is shifting away from scarce HBM toward high-capacity LPDDR5X memory, while export restrictions on Nvidia create a rare $16B–$22B opening for Intel's data center GPU business ahead of Q2 2027 mass production.
- **Editorial Angle:** Explain why AI inference chips need memory capacity more than raw training speed, how Intel's LPDDR5X design sidesteps HBM bottlenecks, and why non-binding commitments still face export-control risks.
- **Sources:** https://www.techtarget.com/news/intel-reportedly-lands-up-to-22b-in-china-ai-chip-commitments/886619/, https://www.techradar.com/pro/intel-jumps-on-new-nvidia-restrictions-to-secure-big-orders-for-its-ai-chips-in-china-two-million-crescent-island-d270-gpus-could-be-worth-usd20-billion

### 4. Apple Patches Actively Exploited MobileBackup Zero-Day (CVE-2026-145459) in iOS 27.3.1 and iPadOS 27.3.1 (Priority: 4.15/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Beginner` | **Format:** Security Alert
- **Dates:** Published `2026-12-21` | Discovered `2026-12-29`
- **Scores:** Importance `4/5`, Recency `4/5`, Credibility `Confirmed`
- **Summary:** Apple released iOS 27.3.1 and iPadOS 27.3.1 on December 21, 2026 to fix CVE-2026-145459, a MobileBackup SQLite database processing flaw actively exploited in targeted attacks and discovered by OpenAI's Maddie Stone and Citizen Lab's Bill Marczak.
- **Why It Matters:** Demonstrates ongoing spyware targeting of iOS backup subsystems and why users should immediately install point security updates.
- **Editorial Angle:** Clear explanation of how crafted backup databases trigger code execution and why updating to iOS/iPadOS 27.3.1 immediately matters.
- **Sources:** https://support.apple.com/en-us/150281

## Filtered / Held-Back Items

- **Anthropic Launches Claude Opus 5.6 and Sonnet 5.6 with Adaptive Thinking and 3D Builds** (Artificial Intelligence, Importance `4/5`, `Confirmed`): *No valid canonical source URLs: Generic homepage URL is not a valid article source (anthropic.com): https://www.anthropic.com*
