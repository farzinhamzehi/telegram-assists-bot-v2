# Research Notes: Meta Releases Open-Weight Muse Glimmer 1.5 (30B) Multimodal Model Under Apache 2.0

## Metadata
- **Slug:** `2026-12-28_meta-muse-glimmer-1-5`
- **Topic:** Meta Releases Open-Weight Muse Glimmer 1.5 (30B) Multimodal Model Under Apache 2.0
- **Category:** `Artificial Intelligence`
- **Primary Audience:** `Advanced`
- **Credibility Status:** `Confirmed`
- **Recommended Format / Template:** `Technical Explainer` / `tool_framework_explainer.md` (or `ai_breakthrough_news.md`)
- **Original Publication Date:** `2026-12-18`
- **Actual Event Date:** `2026-12-18`
- **Discovery Date:** `2026-12-28`

## Canonical Source Links
1. **Primary (Meta AI Research Blog):** https://research.meta.ai/blog/muse-glimmer-1-5
2. **Primary (Hugging Face Model Card):** https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
3. **Secondary (Independent Evaluation — Artificial Analysis):** https://artificialanalysis.ai/articles/meta-muse-glimmer-1-5

---

## Verified Facts (Strictly Separated from Analysis)

| Claim | Primary Source URL | Cross-Check URL |
| :--- | :--- | :--- |
| Meta introduced **Muse Glimmer 1.5**, a 30B dense multimodal language model for local agentic and coding workflows, on **December 18, 2026**. | https://research.meta.ai/blog/muse-glimmer-1-5 | https://artificialanalysis.ai/articles/meta-muse-glimmer-1-5 |
| Released under the **Apache 2.0** license on Hugging Face (`meta-models/Muse-Glimmer-1.5-30B`) and `dev.meta.ai`. | https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B | https://artificialanalysis.ai/articles/meta-muse-glimmer-1-5 |
| Supports native **text, image, and video** inputs, with controllable reasoning effort (`low`, `medium`, `high`, `xhigh`) and knowledge cutoff `2026-02-28`. | https://research.meta.ai/blog/muse-glimmer-1-5 | https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B |
| Supports up to **1M tokens** of context locally: with 4-bit KV-cache quantization, **INT4** uses `~22.1 GiB` (2.0% avg degradation across 16 benchmarks) and **NVFP4** (for NVIDIA Blackwell+ GPUs such as RTX 50-series) uses `~21.8 GiB` (1.3% degradation), excluding `~2.5–3.5 GiB` runtime/activation buffers. | https://research.meta.ai/blog/muse-glimmer-1-5 | — |
| On 24 GiB GPUs, fits **512K context** or **1M context** with vision encoder CPU offloading; **32 GB RAM** fits the full 1M context window. | https://research.meta.ai/blog/muse-glimmer-1-5 | — |
| Ships with **DFlash-2** speculative-decoding drafters and open-source **`muse-inference`** package (built on PyTorch, ExecuTorch, and Helion), plus support for `llama.cpp`, `ExecuTorch`, `vLLM`, `SGLang`, and `TorchTitan`. | https://research.meta.ai/blog/muse-glimmer-1-5 | — |
| Independent **Artificial Analysis Intelligence Index v5.1**: scored **31** (`xhigh`), the highest-scoring open-weights model under 40B parameters at launch (ahead of Qwen4 35B A3B at 24, MiMo-V2.6-Pro 1.02T at 27, and Mistral Large 4 1.05T at 24). | https://artificialanalysis.ai/articles/meta-muse-glimmer-1-5 | https://research.meta.ai/blog/muse-glimmer-1-5 |
| Agentic & coding benchmark leaps over Muse Glimmer 1.0: **DeepSWE v1.1** jumped from `4.4%` to `74.1%`; **Terminal-Bench 4.1** jumped from `0.5%` to `34.8%` (AA) / `34.9%` (Meta); **FrontierCode-AA 2.0** jumped from `1.3%` to `26.2%`; **AA-Briefcase** rose from `487` to `1545` Elo (AA) / `1547` (Meta). | https://research.meta.ai/blog/muse-glimmer-1-5 | https://artificialanalysis.ai/articles/meta-muse-glimmer-1-5 |
| **Weakness / Trade-off:** General factual knowledge (`AA-Omniscience`) dropped from `28%` to `21%` accuracy; the model declines to answer `51%` of questions (up from `5%` in Glimmer 1.0), which lowers its hallucination rate from `84%` to `34%`. | https://artificialanalysis.ai/articles/meta-muse-glimmer-1-5 | — |
| Meta is **not** serving Muse Glimmer 1.5 on its own hosted API at launch; API pricing depends on third-party providers. | https://artificialanalysis.ai/articles/meta-muse-glimmer-1-5 | — |

---

## Analysis & Technical Context (Separated from Facts)

- **Why It Matters for Engineers & Researchers:** Muse Glimmer 1.5 demonstrates a major shift in small-footprint local AI: instead of optimizing for broad trivia recall, Meta aggressively tuned a 30B dense model for **agentic coding, tool-call efficiency, and 1M-token local context**. By pairing 4-bit KV-cache quantization (`~21.8–22.1 GiB` for weights + 1M KV cache) with **DFlash-2** speculative decoding, developers can keep entire repositories and long agent execution traces in memory on a single 32 GB Mac or consumer GPU without cloud latency or per-token API costs.
- **Architectural Trade-off:** The sharp drop in hallucination rate (`84%` -> `34%`) alongside a `51%` abstention rate on `AA-Omniscience` shows deliberate calibration toward refusing uncertain factual queries—a desirable property for autonomous coding agents where silent fabrication is costly, even though it reduces standalone encyclopedic QA scores.

## Explicit Caveats & Unknowns
- **Memory Overhead:** The `~21.8–22.1 GiB` figures exclude `~2.5–3.5 GiB` of runtime compute and activation buffers; 24 GiB GPUs require capping context at 512K or offloading the vision encoder to CPU for 1M context.
- **Hosted API Availability:** Not hosted on Meta's own API at launch; cloud pricing varies by third-party inference providers.
- **Benchmark Differences:** Slight score variations exist between Meta's self-reported `xhigh` suite (e.g., Terminal-Bench 4.1-AA `34.9%`, AA-Briefcase v1.1 `1,547`) and Artificial Analysis's independent run (`34.8%`, `1,545` Elo, Index v5.1 `31` vs v5.0.2 `34`).
