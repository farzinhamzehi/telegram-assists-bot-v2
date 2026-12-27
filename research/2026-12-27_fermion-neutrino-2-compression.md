# Research Notes: Fermion Research Neutrino-2

- **Slug:** `2026-12-27_fermion-neutrino-2-compression`
- **Primary Audience:** `Intermediate`
- **Domain:** `AI` (cross-cutting `Hardware & Computing`)
- **Credibility Status:** `Confirmed`
- **Original Publication Date:** 2026-12-23
- **Discovery Date:** 2026-12-27
- **Primary Sources:**
  - Official model page: https://www.fermionresearch.com/models/neutrino-2/ (HTTP 200)
  - Hugging Face model card: https://huggingface.co/FermionResearch/Neutrino-2 (HTTP 200)
  - Independent reporting: https://www.tomshardware.com/tech-industry/artificial-intelligence/ai-startup-crams-26-4b-reasoning-model-into-4-8gb-file-for-fanless-macbook-air-and-8gb-nvidia-gpus-neutrino-2-hits-102-tokens-per-second-but-early-testers-report-endless-loops (HTTP 200)

## Verified Facts (Primary Sources)
1. **Model & Compression:** Neutrino-2 is a **26.4-billion-parameter** looped reasoning model compressed **10.87x** from **52.14 GB** (16-bit weights) down to **4.80 GB** — also **4.07x** smaller than the **19.53 GB** official release of Thinking Machines Lab's Inkling-2-Mini.
2. **Benchmark Retention:** Across nine public benchmarks (11,689 prompts, B=30,000 thinking token budget), Fermion reports **86.97%** average vs **88.01%** for the official release (**98.8% retained**), tying or beating the base on 4/9 suites (MATH-500: 98.40%, HumanEval+: 93.29%, MGSM: 89.78%, BFCL single-turn: 78.06%).
3. **Consumer Hardware Performance:** Sustains **102.1 tok/s** (150 tok/s peak) on a fanless **16 GB MacBook Air (M5)** using speculative decoding. Full **131K context** fits in **6.3 GB RAM** via Fermion-KV. Runs on Apple Silicon (Metal 4) and NVIDIA GPUs (Turing+, 8 GB+ VRAM for full speed; 6 GB with experts spilled to system memory).
4. **Distribution:** Ships via `pip install -U fermion-research` with local Studio UI, OpenAI-compatible HTTP server, and open-source agent interface Fermion Collider (Apache-2.0).

## Independent Verification & Nuance
- Tom's Hardware (late December 2026) and community testers corroborate the 4.8 GB size and high local speed on laptop/consumer GPU hardware, while flagging an important caveat: aggressive quantization on a looped reasoning architecture can trigger **endless/repetition loops** in real-world use despite Fermion reporting zero infinite loops in its internal benchmark suite.

## Editorial Analysis (Separate from Facts)
- **Why it matters:** This is a concrete step toward running serious reasoning models completely offline on ordinary laptops and mid-range GPUs without cloud API costs or privacy tradeoffs.
- **Balanced takeaway:** The compression ratio (10.87x) and memory footprint (4.80 GB) are impressive, though developers evaluating it for production agents should test loop-termination behavior carefully.
