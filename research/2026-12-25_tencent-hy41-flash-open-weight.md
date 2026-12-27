# Research Brief: Tencent Hy4.1 Flash Open-Weight Release

- **Slug:** `2026-12-25_tencent-hy41-flash-open-weight`
- **Domain:** AI (Secondary: Software Development)
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`
- **Discovery Date:** 2026-12-25
- **Event / Release Date:** 2026-12-22 to 2026-12-24 (Hugging Face model repo created `2026-12-22T12:27:47Z`, last modified `2026-12-24T08:06:30Z`; announcement coverage `2026-12-24`)

## Primary Sources (Verified Directly)

1. Hugging Face Official Model Card — `https://huggingface.co/tencent/Hy4.1-flash` (HTTP 200 verified via HF API + README)
2. Hugging Face INT4 Quantized Release — `https://huggingface.co/tencent/Hy4.1-flash-INT4` (HTTP 200 verified via HF API)
3. GitHub Official Repo — `https://github.com/Tencent-Hunyuan/Hy4.1-flash` (linked from official README)
4. Official Website — `https://hy.tencent.ai/research/hy4-flash` (linked from official README)
5. vLLM Integration Recipe — `vllm/vllm-openai:hy41-flash` (confirmed via search / vLLM docs)

## Verified Facts

- **Model Family & Release:** Tencent released **Hy4.1 flash** and **Hy4.1 flash-INT4** as open-weight multimodal instruct models under the **Tencent Hy License** (not OSI permissive; commercial scale restrictions apply).
- **Scale & Parameters:**
  - Total parameters: ~**220B** (155.5B core backbone + 63.5B Engram n-gram embedding table + 0.43B ViT + 0.85B DFly2.1 speculative drafter).
  - Activated parameters per token: **11.3B text + 0.43B vision** (~12B total active).
- **Context Window:** Up to **1M tokens (1,048,576 tokens)**.
- **Modalities:** Native text + image input, text output (`image-text-to-text`).
- **Key Architectural Changes vs Hy4:**
  1. **Hybrid attention:** Interleaved sparse attention (`IndexPool`, up to 2,048 tokens) and sliding-window attention (SWA, 512-token window) at a **1:3 ratio**, using Multi-head Latent Attention (MLA).
  2. **LatentMoE:** 41 MoE layers (plus 1 dense FFN layer); 512 routed experts per layer, **16 routed experts + 1 shared expert** activated per token in a compressed latent space (1,536 dim).
  3. **Engram (N-gram Embedding):** 63.5B/63.4B learned bigram/trigram table via multi-head hash lookups at layers 1, 11, 21, 31.
  4. **DFly2.1 Drafter:** Built-in 5-layer, 0.85B speculative decoding drafter reusing KV cache and sparse indices.
- **Capabilities & Reported Benchmarks (Tencent self-reported):**
  - Strong gains in everyday knowledge work (slides, documents, spreadsheets), single-prompt frontend development (SVG, 2D animation, visual design), and computer use.
  - **OSWorld 2.1:** **74.9%** task success rate (+6.8 points over Hy4 flash).
  - Supports toggling reasoning via `reasoning_effort`: `"high"` (default) and `"no_think"`.
- **Ecosystem Support:** Day-one support for vLLM and SGLang; Transformers PR noted in README; GGUF community link provided (`AngelSlim/Hy4.1-flash-GGUF`).

## Analysis (Editorial Context — Separated from Facts)

- **Why It Matters:** Running a 220B-class multimodal model with only ~12B active parameters and a 1M context window lowers inference cost dramatically for high-volume developer workflows, frontend prototyping, and computer-use agents.
- **Practical Caveat:** While weights are open on Hugging Face, it uses the **Tencent Hy License** (custom license, not MIT/Apache 2.0), and self-hosting requires significant memory (including host RAM for Engram lookup tables and multi-GPU TP/EP for INT4 via vLLM). The 74.9% OSWorld 2.1 figure is vendor-reported and should be framed clearly as Tencent's claim.
