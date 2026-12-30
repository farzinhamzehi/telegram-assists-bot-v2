# CodeHub Topic Radar (`research/topic_radar.md`)

- **Eligible Ranked Stories:** 4
- **Filtered / Held Back (Low-Value, Stale, or Unverified):** 1
- **Duplicates Merged:** 0

## Ranked Editorial Candidates

### 1. Moore Threads Unveils MTT S6000 AI GPU, 256-GPU C256 Supernode, and KUAE 3.0 100K-GPU Cluster (Priority: 5.0/5.0)
- **Category:** Hardware & Computing | **Target Audience:** `Advanced` | **Format:** Technical Explainer
- **Dates:** Published `2026-12-29` | Discovered `2026-12-30`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** At its MUSA Developer Conference (MDC 2026) on December 29, 2026, Chinese GPU designer Moore Threads unveiled the MTT S6000 flagship AI training GPU (144GB HBM3e, native FP4–FP64, 3x AI compute and 2.7x memory bandwidth over S5000), the 16-GPU SGX6000H server, the liquid-cooled 256-GPU MTT C256 supernode (610 PFLOPS, 37TB memory), and the KUAE 3.0 architecture targeting 100,000-GPU clusters.
- **Why It Matters:** The announcement illustrates how Chinese silicon vendors are moving from standalone accelerators to rack-scale liquid-cooled supernodes and 100K-GPU cluster blueprints to compete with Nvidia rack architectures, though regulatory disclosures note the hardware is still in early customer evaluation without immediate commercial revenue.
- **Editorial Angle:** Break down the MTT S6000 memory/compute architecture (144GB HBM3e, FP4, 256-GPU copper-interconnect C256 supernode, KUAE 3.0 240-Exaflops/185MW blueprint) while highlighting the regulatory caveat that volume shipments and revenue remain in pre-order evaluation.
- **Sources:** https://www.caixinglobal.com/2026-12-29/chinas-moore-threads-unveils-new-ai-chip-100000-gpu-cluster-plan-102520232.html, https://www.yicaiglobal.com/news/chinas-moore-threads-unveils-new-generation-gpu-products, https://technode.com/2026/12/29/moore-threads-unveils-new-ai-training-and-inference-chips-alongside-100000-gpu-cluster/, https://www.citynewsservice.cn/articles/china-biz-buzz/tech/moore-threads-launches-next-gen-flagship-cpu-png9xqzm

### 2. CISA Adds Three Actively Exploited Vulnerabilities to KEV Catalog on December 28, 2026 (Priority: 4.45/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Intermediate` | **Format:** Security Alert
- **Dates:** Published `2026-12-28` | Discovered `2026-12-30`
- **Scores:** Importance `4/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** On December 28, 2026, CISA added three actively exploited flaws to its Known Exploited Vulnerabilities catalog: Six Apart Movable Type code injection (CVE-2026-139968), SonicWall SMA1000 authentication bypass (CVE-2026-152654), and Rocket Software Rocket Terminal Emulator missing authentication (CVE-2026-155261).
- **Why It Matters:** Federal agencies and enterprise security teams face mandatory remediation deadlines as attackers actively weaponize authentication bypass and code injection flaws in internet-facing appliances and CMS platforms.
- **Editorial Angle:** Summarize the newly added CISA KEV vulnerabilities (Movable Type and Rocket Terminal Emulator alongside SonicWall) and immediate mitigation priorities.
- **Sources:** https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog

### 3. TSMC Reportedly Finalizes 5% to 10% Price Hike on 2nm, 3nm, and 5nm Nodes for Q1 2027 (Priority: 4.23/5.0)
- **Category:** Hardware & Computing | **Target Audience:** `General technology audience` | **Format:** Industry Analysis
- **Dates:** Published `2026-12-29` | Discovered `2026-12-30`
- **Scores:** Importance `4/5`, Recency `5/5`, Credibility `Reported`
- **Summary:** Taiwanese financial media reported on December 28-29, 2026, that TSMC plans to raise advanced-node wafer pricing (2nm, 3nm, and 5nm) by 5% to 10% starting in Q1 2027, with extra surcharges for unallocated HPC orders as advanced capacity utilization hovers near 97%.
- **Why It Matters:** Higher leading-edge wafer pricing directly impacts the bill of materials for next-generation AI accelerators, server CPUs, and flagship mobile SoCs across NVIDIA, AMD, Apple, and hyperscalers.
- **Editorial Angle:** Explain why 97% utilization on 2nm/3nm nodes gives TSMC pricing leverage over hyperscale HPC and AI chipmakers, while clearly noting TSMC declined to confirm pricing specifics.
- **Sources:** https://stocktwits.com/news-articles/markets/equity/tsmc-reportedly-eyes-up-to-10-hike-in-advanced-chip-prices-surcharge-for-extra-hpc-orders/cNdwhhMRaau, https://daily.semidoped.com/p/daily-update-tuesday-december-29th

### 4. C-Kernel-Engine: Declarative CPU-Native Numerical Compiler for Local LLM Inference (Priority: 3.6/5.0)
- **Category:** Software Development & Programming | **Target Audience:** `Advanced` | **Format:** Technical Explainer
- **Dates:** Published `2026-12-28` | Discovered `2026-12-30`
- **Scores:** Importance `3/5`, Recency `4/5`, Credibility `Confirmed`
- **Summary:** C-Kernel-Engine lowers neural network model circuits into explicit, inspectable C runtimes compiled to shared libraries (.so) with hardware-aware SIMD kernels (AVX2, ARM NEON) and strict <1e-5 numerical parity against PyTorch and llama.cpp.
- **Why It Matters:** Demonstrates an alternative compiler-first approach to CPU LLM inference without heavy GPU framework dependencies, letting systems engineers inspect exact memory buffer offsets.
- **Editorial Angle:** Explain how circuit-to-C lowering and explicit buffer-sharing IR enable deterministic CPU inference.
- **Sources:** https://github.com/C-Kernel-Engine/C-Kernel-Engine

## Filtered / Held-Back Items

- **EeroQ Completes Tapeout of 16,000-Electron Maple Lake Quantum Processor for Sandia CMOS Fab** (Science & Emerging Technologies, Importance `4/5`, `Confirmed`): *Stale story (22d old as of 2026-12-30; original_publication_date=2026-12-08)*
