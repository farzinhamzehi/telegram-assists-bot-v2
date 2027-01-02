# Research Notes: RedKnot-MLA — Cross-Prefix Deep-State Reuse for Multi-Agent Systems

- **Slug:** `2027-01-02_redknot-mla-cross-prefix-reuse`
- **Topic:** RedKnot-MLA: Cross-Prefix Deep-State Reuse for Multi-Agent Systems on DeepSeek-V4.1-Flash
- **Category:** `Artificial Intelligence`
- **Primary Audience:** `Advanced`
- **Credibility Status:** `Confirmed`
- **Original Publication Date:** `2026-12-29` (arXiv:2612.46785v1)
- **Event Date:** `2026-12-29`
- **Template Suggestion:** `templates/technical-explainer.md` (or `templates/breaking-news.md`)

---

## Verified Facts (Strictly Separated from Analysis)

| Claim | Primary Source URL | Cross-Check URL |
| :--- | :--- | :--- |
| **Paper & Authors:** Xiaohongshu (REDnote AI) Infrastructure & Distributed Systems Group published *RedKnot-MLA: Cross-Prefix Deep-State Reuse for Multi-Agent Systems on DeepSeek-V4.1-Flash* (`arXiv:2612.46785v1`) on December 29, 2026. | https://arxiv.org/abs/2612.46785 | https://papers.cool/arxiv/2612.46785 |
| **Open-Source Repository:** The project's code and runtime ecosystem are hosted at `rednote-machine-learning/RedKnot` (built atop `DeepInfer` and extending `RedKnot` head-aware KV reuse). | https://github.com/rednote-machine-learning/RedKnot | https://arxiv.org/html/2612.46785v1 |
| **Cross-Prefix Miss Rate in Multi-Agent DAGs:** Conventional exact-prefix caching misses **44%–69%** of uncached prefill tokens overall (**54%–87%** along the DAG critical path) because subagents prepend distinct role prompts before shared source files, tool outputs, and retrieved docs. | https://arxiv.org/abs/2612.46785 | https://arxiv.org/html/2612.46785v1 |
| **Core Mechanism:** RedKnot-MLA physically decouples prefix-insensitive local sliding-window attention (SWA) KV states (shared read-only zero-copy) from prefix-sensitive global `C2`/`C1` compressed MLA states (selectively recovered via `128/128` boundary guards, Layer-2 JL-sketch top-6% interior blocks, and parity-aware sparse Copy-on-Write), compacting matched rows at Layer 3 and using mask-free fused dual-bank sparse MLA kernels (`flash_mla_sparse_fwd`). | https://arxiv.org/html/2612.46785v1 | https://papers.cool/arxiv/2612.46785 |
| **Hardware Targets:** Evaluated on `8× Huawei Ascend 950DT` NPU clusters (CANN 9.3) with dual-backend operator optimizations also implemented for `NVIDIA H200` (Hopper SM90). | https://arxiv.org/html/2612.46785v1 | https://arxiv.org/abs/2612.46785 |
| **Cost Reduction:** On `8× Huawei Ascend 950DT`, RedKnot-MLA reduces end-to-end SWE-Pro coding inference cost to **$0.025/task** on average (**$0.019/task** on OpenCode) — **3.2× cheaper** than standard Prefix Caching on the same node and **35×–205× cheaper** than frontier commercial APIs ($0.88–$5.12/task). | https://arxiv.org/abs/2612.46785 | https://arxiv.org/html/2612.46785v1 |
| **Accuracy Parity:** Preserves exact macro accuracy parity across eight multi-agent frameworks (**82.0% vs. 82.0%**, 0.00 pp net shift; including 99.6% on OpenCode, 99.4% on Pi Agent, 95.0% on Claude Code, 100% on RepoQA, and 73.7% on Society-of-Mind). | https://arxiv.org/html/2612.46785v1 | https://papers.cool/arxiv/2612.46785 |
| **Throughput, Latency & HBM Gains:** Accelerates `B=1` serving QPS by **1.99×–4.12×** (mean **2.64×**), lowers `B=32` latency by **20.3%–45.4%** (mean **-31.8%**), completes **+25.1% to +72.0%** more tasks in a 10-minute `B=16` window (mean **+45.1%**), cuts per-rank `B=16` HBM by **60.5%–64.0%** (**3.2×** session capacity), and reduces single-node KV transfer by **55.7%–60.8%**. | https://arxiv.org/html/2612.46785v1 | https://papers.cool/arxiv/2612.46785 |

---

## Analysis (Strictly Separated from Facts)

- **Why It Matters for AI Systems & Agent Engineers:** Multi-agent coding and research harnesses (such as OpenCode, Claude Code, AutoGen, and GPT-Researcher) execute as DAGs where multiple specialized subagents read the exact same repository files, ASTs, and tool outputs. Standard radix-tree prefix caching only hits when prompts share an identical token prefix from index 0—so changing a subagent's system prompt invalidates the entire downstream KV cache. RedKnot-MLA demonstrates that for modern Multi-head Latent Attention (MLA) + sliding-window architectures like `DeepSeek-V4.1-Flash`, local SWA states are largely prefix-invariant and can be reused zero-copy across different agent prompts, while only global compressed states need selective recovery.
- **Infrastructure & Hardware Signal:** Beyond the algorithmic contribution, deploying production-grade sparse MLA kernels on `8× Huawei Ascend 950DT` NPUs alongside `NVIDIA H200` highlights how Chinese AI labs are co-designing serving runtimes across both domestic NPUs and NVIDIA Hopper GPUs to push agentic coding economics down to ~$0.02/task.

---

## Explicit Caveats & Operational Boundaries

1. **Minimum Reuse Threshold:** Running Layers `L0–L2` uncompacted imposes an irreducible **7.5% layer floor** (3 of 40 layers) plus collective CP8 plan voting and 64-D JL-sketch capture. Prompts with batch skippable ratio below `γ_min = 0.20` (or isolated single-turn chat requests with no cross-agent reuse) bypass compaction on the native fast path.
2. **Cold Donor Overhead:** First-touch cold donors with zero subsequent reuse incur a **4%–7%** inline capture and hashing tax, requiring at least two downstream consumer reuses to amortize.
3. **Heterogeneous Batch Dilution:** Because Layer-3 compaction requires unanimous all-rank CP8 agreement (`D ≥ 256` and `D/Q ≥ 0.20`), co-scheduling one high-reuse subagent alongside several unshared prompts in the same 8,192-token chunked-prefill step can dilute `D/Q` below 20% and suppress compaction.
4. **Architecture Specificity:** The `RedKnot-MLA` design specifically targets hybrid SWA + Multi-head Latent Attention (MLA) architectures (demonstrated on `DeepSeek-V4.1-Flash` atop `DeepInfer`), rather than arbitrary dense attention models.
