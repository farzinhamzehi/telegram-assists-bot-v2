# CodeHub Topic Radar (`research/topic_radar.md`)

- **Eligible Ranked Stories:** 3
- **Filtered / Held Back (Low-Value, Stale, or Unverified):** 0
- **Duplicates Merged:** 0

## Ranked Editorial Candidates

### 1. Ruby 4.1.0 Released with Production-Ready ZJIT, 16% Lower Rails Memory, Per-Ractor GC, and Post-Quantum Cryptography (Priority: 5.0/5.0)
- **Category:** Software Development & Programming | **Target Audience:** `Advanced` | **Format:** Breaking Tech News
- **Dates:** Published `2026-12-25` | Discovered `2026-12-29`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** Ruby 4.1.0 ships with production-ready Rust-based ZJIT compiler, 16% lower memory usage on railsbench (96 MB), per-Ractor garbage collection, Windows YJIT support, and NIST post-quantum cryptography (ML-KEM, ML-DSA, SLH-DSA) via OpenSSL 3.5+.
- **Why It Matters:** Marks a major milestone for Ruby's next-generation JIT architecture (ZJIT), substantially cuts production Rails memory overhead, enables true parallel GC per Ractor without stop-the-world pauses, and brings post-quantum cryptographic readiness to RubyGems and standard libraries.
- **Editorial Angle:** Deep architectural breakdown of ZJIT's production readiness vs YJIT, the 16% Rails memory reduction, per-Ractor GC parallelism, and built-in PQC support for production backends.
- **Sources:** https://www.ruby-lang.org/en/news/2026/12/25/ruby-4-1-0-released/, https://www.phoronix.com/news/Ruby-4.1-Released, https://linuxiac.com/ruby-4-1-released-with-production-ready-zjit-lower-memory-usage/

### 2. GitHub Secret Scanning Expands to Anthropic OAuth Tokens and Baseten API Keys with Default Push Protection (Priority: 4.45/5.0)
- **Category:** Software Development & Programming | **Target Audience:** `Intermediate` | **Format:** Breaking Tech News
- **Dates:** Published `2026-12-26` | Discovered `2026-12-29`
- **Scores:** Importance `4/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** GitHub added native secret scanning detectors for Anthropic OAuth access tokens, refresh tokens, client secrets, and Baseten API keys, enabling default push protection to block accidental commits.
- **Why It Matters:** As AI agent and LLM integrations proliferate across repositories, leaked OAuth and inference provider keys have become a primary supply-chain vector; default push protection prevents credential exposure before code reaches remote branches.
- **Editorial Angle:** Practical developer security update explaining how GitHub's new AI-provider secret detectors and push protection protect LLM workflows.
- **Sources:** https://blog.github.com/changelog/2026-12-26-secret-scanning-adds-anthropic-and-baseten-detectors/

### 3. Frontier Model Forum Adds NVIDIA and SpaceXSI Ahead of Federal AI Accord Deadlines (Priority: 4.15/5.0)
- **Category:** Technology Companies & Industry | **Target Audience:** `General technology audience` | **Format:** Industry Analysis
- **Dates:** Published `2026-12-21` | Discovered `2026-12-29`
- **Scores:** Importance `4/5`, Recency `4/5`, Credibility `Confirmed`
- **Summary:** NVIDIA and SpaceX's AI unit SpaceXSI joined the Frontier Model Forum alongside Amazon, Anthropic, Google, Meta, Microsoft, and OpenAI, expanding the governance body to eight members.
- **Why It Matters:** Brings compute/hardware and aerospace-agent layers into the industry body coordinating voluntary U.S. AI safety accord compliance.
- **Editorial Angle:** Analyze why adding NVIDIA and SpaceXSI shifts AI governance from pure model labs to the full compute-to-deployment stack.
- **Sources:** https://www.frontiermodelforum.org/updates/announcement-nvidia-and-spacexsi-join-the-frontier-model-forum/
