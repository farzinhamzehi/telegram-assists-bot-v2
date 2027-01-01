# CodeHub Topic Radar (`research/topic_radar.md`)

- **Eligible Ranked Stories:** 4
- **Filtered / Held Back (Low-Value, Stale, or Unverified):** 0
- **Duplicates Merged:** 0

## Ranked Editorial Candidates

### 1. BunkerBuster (CVE-2026-157642): 13-Year-Old Linux Kernel IPv6 Firewall Bypass Patched Across Distros (Priority: 5.0/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Advanced` | **Format:** Security Alert
- **Dates:** Published `2026-12-28` | Discovered `2027-01-01`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** Ikotas Labs disclosed CVE-2026-157642 (BunkerBuster), a 13-year-old bug in Linux kernel nf_ct_frag6_reasm() allowing crafted fragmented IPv6 packets with extension headers to bypass ip6tables and nftables drop rules.
- **Why It Matters:** Any dual-stack or IPv6-enabled Linux server relying on host firewall rules (ip6tables/nftables) to block internal services like SSH can be reached from the public IPv6 internet until patched.
- **Editorial Angle:** Deep technical breakdown of the nf_ct_frag6_reasm() transport header offset mismatch, affected 3.13+ kernels, and upstream/Debian/Ubuntu patch versions.
- **Sources:** https://git.kernel.org/linus/e048a66805d89abb1694a6cdb3353a0ec2322792, https://ikotaslabs.com/en/news/2026-12-28, https://security-tracker.debian.org/tracker/CVE-2026-157642, https://ubuntu.com/security/CVE-2026-157642, https://thehackernews.com/2026/12/new-bunkerbuster-linux-kernel-flaw-lets.html

### 2. HaloPSA Critical Authentication Bypass (CVE-2026-160777) Added to CISA KEV with Jan 3 Deadline (Priority: 5.0/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Intermediate` | **Format:** Security Alert
- **Dates:** Published `2026-12-31` | Discovered `2027-01-01`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** CISA added HaloPSA flaw CVE-2026-160777 (Halo2Shell, CVSS 9.3/9.8) to its KEV catalog on Dec 31, 2026 under active exploitation, giving federal agencies until Jan 3, 2027 to patch.
- **Why It Matters:** Unauthenticated attackers can abuse Slack import parameters on /api/Tickets to run SQL operations, create admin API accounts, and pivot to full system compromise.
- **Editorial Angle:** Urgent self-hosted MSP/ITSM patching alert with affected versions (<2.250.115) and forensic triage guidance.
- **Sources:** https://www.cve.org/CVERecord?id=CVE-2026-160777, https://thehackernews.com/2027/01/cisa-orders-federal-agencies-to-patch.html

### 3. SK hynix Signs €6.53B ASML DUV Lithography Deal for Yongin AI Memory Cluster (Priority: 4.15/5.0)
- **Category:** Technology Companies & Industry | **Target Audience:** `Intermediate` | **Format:** Industry Analysis
- **Dates:** Published `2026-12-30` | Discovered `2027-01-01`
- **Scores:** Importance `4/5`, Recency `4/5`, Credibility `Confirmed`
- **Summary:** SK hynix disclosed a €6.53 billion (~$6.94B) procurement deal with ASML for DUV lithography scanners through Dec 31, 2028 to equip its Yongin and M15X memory fabs.
- **Why It Matters:** Signals sustained multi-year capex expansion in HBM and advanced DRAM capacity to relieve AI data center memory bottlenecks.
- **Editorial Angle:** Why DUV lithography remains critical alongside EUV for HBM and DRAM scaling in 2027–2028.
- **Sources:** https://www.eenewseurope.com/en/sk-hynix-asml-duv-order/

### 4. Google TPU 2027 Production Volume Set to Rival Nvidia as Meta Leases 375MW via Crux AI (Priority: 3.93/5.0)
- **Category:** Hardware & Computing | **Target Audience:** `Intermediate` | **Format:** Industry Analysis
- **Dates:** Published `2026-12-30` | Discovered `2027-01-01`
- **Scores:** Importance `4/5`, Recency `4/5`, Credibility `Reported`
- **Summary:** Industry forecasts indicate Google's 2027 TPU packaging volume at TSMC will roughly match Nvidia GPU output, backed by external capacity deals including Meta's 375MW Crux AI lease.
- **Why It Matters:** Marks a structural shift in AI compute as hyperscalers move from captive custom silicon to externalizing TPU infrastructure against Nvidia.
- **Editorial Angle:** How externalized TPU capacity changes hyperscaler leverage in 2027.
- **Sources:** https://mlq.ai/news/google-tpu-production-2027/
