# Research Notes: Alibaba Releases Qwen-Image-3.5 (`2027-01-01_alibaba-qwen-image-3-5`)

- **Topic:** Alibaba Releases Qwen-Image-3.5 with 100+ Round Edit Consistency, 10-Reference Blending, and Native RGBA Transparency
- **Slug:** `2027-01-01_alibaba-qwen-image-3-5`
- **Category:** `Artificial Intelligence`
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`
- **Original Publication Date:** `2026-12-30`
- **Actual Event Date:** `2026-12-30`
- **Template Suggestion:** `templates/breaking-news.md` (or Product/Model Release post format)

---

## Verified Facts (Strictly Separated from Analysis)

| Claim | Primary Source URL | Cross-Check URL |
| :--- | :--- | :--- |
| Alibaba Cloud launched **Qwen-Image-3.5** (`qwen-image-3.5`) on **December 30, 2026** as a unified image generation and editing model supporting text-to-image, image-to-image, region selection, masking, and brush annotations. | [Alibaba Cloud Model Studio Docs](https://www.alibabacloud.com/help/en/model-studio/qwen-image-3-5) | [The Decoder](https://the-decoder.com/alibaba-says-qwen-image-3-5-can-preserve-image-details-through-hundreds-of-edits/) |
| The model maintains pixel-level consistency across **more than 100 rounds** of consecutive iterative editing (with Alibaba demos showing 500 outfit swaps on the Mona Lisa, a 158-step handwritten letter, and a 42-step Sokoban puzzle). | [Alibaba Cloud Model Studio Docs](https://www.alibabacloud.com/help/en/model-studio/qwen-image-3-5) | [The Decoder](https://the-decoder.com/alibaba-says-qwen-image-3-5-can-preserve-image-details-through-hundreds-of-edits/) |
| Supports up to **10 reference images** in a single request to combine people, products, accessories, backgrounds, and styles while preserving subject identity, scale, perspective, and lighting. | [Alibaba Cloud Model Studio Docs](https://www.alibabacloud.com/help/en/model-studio/qwen-image-3-5) | [The Decoder](https://the-decoder.com/alibaba-says-qwen-image-3-5-can-preserve-image-details-through-hundreds-of-edits/) |
| Supports **4-channel RGBA output** with a native alpha channel, allowing direct generation of transparent-background logos, icons, product cutouts, and game sprite sheets without post-processing background removal. | [Alibaba Cloud Model Studio Docs](https://www.alibabacloud.com/help/en/model-studio/qwen-image-3-5) | [The Decoder](https://the-decoder.com/alibaba-says-qwen-image-3-5-can-preserve-image-details-through-hundreds-of-edits/) |
| Supports multilingual text rendering across **dozens of languages** (including Chinese, English, Japanese, Korean, Spanish, Portuguese, German, French, Arabic, and Hindi) and uses an agentic architecture for real-world knowledge. | [Alibaba Cloud Model Studio Docs](https://www.alibabacloud.com/help/en/model-studio/qwen-image-3-5) | [The Decoder](https://the-decoder.com/alibaba-says-qwen-image-3-5-can-preserve-image-details-through-hundreds-of-edits/) |
| **API Availability & Pricing (Alibaba Cloud Model Studio):** Deployed across Singapore, US (Virginia), China (Beijing), Hong Kong, Frankfurt, and Tokyo. Global output pricing is **$0.011307/image (1K)** and **$0.022613/image (2K)** (Singapore International: **$0.012/image (1K)** and **$0.024/image (2K)**); input images billed at $0.007067/image (Global) or $0.008/image (Singapore Intl). Rate limits: **60 RPM** and **10 concurrent asynchronous tasks**. | [Alibaba Cloud Model Studio Docs](https://www.alibabacloud.com/help/en/model-studio/qwen-image-3-5) | — |
| **Technical Capabilities & Constraints:** Input modalities: Text and images. Output modality: Image. Prompt Rewriting: Supported. Negative Prompt: **Not supported**. | [Alibaba Cloud Model Studio Docs](https://www.alibabacloud.com/help/en/model-studio/qwen-image-3-5) | — |

---

## Analysis (Separated from Facts)

### Why It Matters
1. **Solving Multi-Turn Image Drift:** Most diffusion and autoregressive image editors accumulate artifacts, shift faces, or degrade unedited pixels after 3–5 sequential prompts. Maintaining pixel-level stability across 100+ rounds turns AI image editing from a one-shot lottery into a deterministic, step-by-step design workflow.
2. **Native RGBA Eliminates Fragile Matting Pipelines:** Developers building UI kits, e-commerce product pipelines, or 2D game assets normally have to chain a generator with a separate segmentation/matting model (which struggles with glass refraction, hair, and glow effects). Native 4-channel RGBA PNG output removes that extra inference stage.
3. **High-Volume API Economics:** At ~$0.011 per 1K output image and ~$0.023 per 2K output image with 10-image multi-reference conditioning, Qwen-Image-3.5 targets production SaaS, ad-tech, and localization pipelines rather than just consumer chat.

---

## Caveats & Unknowns
- **Closed Weights at Launch:** Unlike Alibaba's open-weight Qwen text/audio releases, `qwen-image-3.5` launched strictly as a hosted API on Alibaba Cloud Model Studio without public model weights on Hugging Face or GitHub.
- **Self-Reported Benchmarks:** The 100+ round consistency claim and 500-step Mona Lisa / 42-step Sokoban demonstrations come from Alibaba's official documentation and release demos; independent third-party stress testing is still emerging.
- **No Negative Prompts:** Developers migrating workflows from Stable Diffusion/Flux pipelines should note that negative prompts are explicitly unsupported in the Model Studio API for `qwen-image-3.5`.
