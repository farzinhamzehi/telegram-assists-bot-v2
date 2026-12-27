# Research Notes: Z.ai Releases GLM-5.4 Open-Weight Loop Transformer

- **Slug:** `2026-12-24_zai-glm-5-4-open-weight`
- **Pillar:** Artificial Intelligence
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`
- **Event / Release Date:** 2026-12-23
- **Discovery Date:** 2026-12-24

## Verified Primary Sources
1. Z.ai Official Model Docs (HTTP 200): `https://docs.z.ai/guides/llm/glm-5.4`
2. Hugging Face Official Model Repo (HTTP 200): `https://huggingface.co/zai-org/GLM-5.4`
3. Z.ai Official Release Blog: `https://z.ai/blog/glm-5.4`
4. GLM-5 Base Technical Report: `https://arxiv.org/abs/2602.15763`

## Verified Facts (Primary Source Checked)
- `zai-org/GLM-5.4` was last modified/released on `2026-12-23T15:32:13.000Z` on Hugging Face.
- Total parameter count via Hugging Face Safetensors API: `753,985,860,610` (~754B parameters, predominantly `F8_E4M3` / `mxfp8`, ~780.25 GB total file size).
- Architecture: First flagship Z.ai model built on a **Loop Transformer** (`glm_loop`) architecture, reusing 28 middle layers of the GLM-5 base model across two iterations per forward pass.
- Z.ai states intelligence levels are comparable to 2T–3T parameter models while keeping deployment footprint closer to ~750B scale.
- Context window: 1,000,000 tokens (1M), max output 128,000 tokens, multimodal inputs (text, image, video, PDF/files).
- Focus: "Generalized Coding" — extending code generation to 3D modeling, video editing, games, and engineering workflows.
- Supported local serving frameworks listed in official README: SGLang, vLLM, TokenSpeed, Hugging Face Transformers.
- License: `license: other` on Hugging Face (custom open-weights license with commercial restrictions for very large entities, NOT MIT like earlier GLM-5.2 / GLM-5.3-Flash releases).

## Editorial Analysis (Separate from Facts)
- **Why it matters:** Shows frontier labs are shifting from pure parameter-count scaling to architectural compute reuse (looping layers), which keeps memory/serving costs much lower while preserving reasoning depth.
- **License nuance:** Developers planning commercial self-hosting should review the custom license terms rather than assuming MIT.
