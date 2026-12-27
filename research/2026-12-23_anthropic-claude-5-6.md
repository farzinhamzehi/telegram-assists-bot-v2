# Research Notes: Anthropic Claude 5.6 (Opus 5.6 & Sonnet 5.6)

- **Slug:** `2026-12-23_anthropic-claude-5-6`
- **Category / Pillar:** Artificial Intelligence
- **Primary Audience:** General technology audience
- **Credibility Status:** `Confirmed` (primary vendor announcement + AWS Bedrock launch blog + independent benchmark coverage)
- **Original Publication Date:** 2026-12-21
- **Event Date:** 2026-12-21
- **Discovery Date:** 2026-12-23

## Canonical Sources
1. Primary announcement: `https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6`
2. AWS Bedrock launch blog: `https://aws.amazon.com/blogs/machine-learning/introducing-claude-opus-5-6-and-claude-sonnet-5-6-on-aws/`
3. Secondary benchmark summary: `https://www.mindstudio.ai/blog/claude-opus-sonnet-5-6-benchmarks`
4. Product pages: `https://www.anthropic.com/claude/opus`, `https://www.anthropic.com/claude/sonnet`

## Verified Facts (Directly from Primary Source)
- Anthropic officially announced and released **Claude Opus 5.6** (`claude-opus-5-6`) and **Claude Sonnet 5.6** (`claude-sonnet-5-6`) on **December 21, 2026**.
- Both models keep **unchanged baseline API token pricing** compared with 5.5:
  - **Claude Opus 5.6:** $4 per million input tokens / $20 per million output tokens.
  - **Claude Sonnet 5.6:** $2 per million input tokens / $10 per million output tokens.
  - **Fast mode** (Opus 5.6, available on Google Cloud and coming soon to the native Claude Platform): up to 2.5x speed at $8 input / $40 output per million tokens.
- **Claude Sonnet 5.6** is now the default model on the `claude.ai` Free plan.
- **Claude 3D Builds:** New artifact type enabling users to describe, refine, and export 3D models for building or 3D printing.
- **Claude Duet:** Both models are rolling out in Anthropic's proactive agent.
- **Thinking Always On (Breaking API Change):** Both Opus 5.6 and Sonnet 5.6 use preserved thinking and support summarized thinking; **thinking is always on**, and API requests that try to disable it return an error. Anthropic advises developers who used Sonnet 5.5 without thinking to set `effort` to `Low` and raise `max_tokens`.
- **Reported Vendor Benchmarks (highest effort setting unless noted):**
  - `FrontierCode 2.0 Main`: Opus 5.6 **57.6%** (Opus 5.5: 47.3%, GPT-6.3 Astra: 44.1%, Gemini 4 Neon: 46.2%), Sonnet 5.6 **52.1%**.
  - `Terminal-Bench 4.1`: Opus 5.6 **73.0%** (Opus 5.5: 69.2%), Sonnet 5.6 **67.9%**.
  - `Terminal-Bench-Science 0.1`: Opus 5.6 **79.3%** (Opus 5.5: 58.7%), Sonnet 5.6 **74.9%**.
  - `AA Intelligence Index v5.1`: Opus 5.6 **65** (Opus 5.5: 55, GPT-6.3 Astra: 61, Gemini 4 Neon: 59), Sonnet 5.6 **59**.
  - `BenchCAD 2.1 (with tools)`: Opus 5.6 **91.4%** (Opus 5.5: 65.3%), Sonnet 5.6 **82.0%**.
  - `AutomationBench 1.5`: Opus 5.6 **63.0%** (Opus 5.5: 27.0%, Gemini 4 Neon: 71.0%), Sonnet 5.6 **50.0%**.
  - `RoboDojo Sim` (Anthropic internal run): Opus 5.6 **82.2%** (Opus 5.5: 39.4%), Sonnet 5.6 **59.6%**.
  - `Harvey LAB 2.0 (Elo)`: Opus 5.6 **2219**, Sonnet 5.6 **2109**.
  - `CVE Rediscovery` (internal, safeguards off): Opus 5.6 **91.2%**, Sonnet 5.6 **85.6%**.
- **Safeguards:** Conservative safeguards covering biology, cybersecurity, a narrow slice of AI research (LLM pretraining), and cryptography. Certain requests may be redirected to an earlier model. Anthropic states it held back general release of Opus 5.6 to strengthen these protections.
- **Availability:** Claude Platform, AWS (Amazon Bedrock), Google Cloud, Microsoft Foundry, and Claude web/desktop/mobile apps.
- **Holiday usage boost:** Up to 2x usage limits on eligible paid plans (Pro, Max, Ultra, Team, seat-based Enterprise) from December 21, 2026 to January 3, 2027 (4 p.m. PT).

## Analysis & Why It Matters
- Keeping token prices flat while making large gains on coding (`FrontierCode 2.0`), science workflows (`Terminal-Bench-Science`), and spatial/CAD reasoning (`BenchCAD 2.1`) shifts the practical frontier without raising API budgets.
- `Claude 3D Builds` signals that frontier models are moving beyond flat code/text outputs into direct, interactive 3D prototyping pipelines.
- For API developers, the mandatory "thinking always on" requirement is the single most important migration gotcha and will break requests that explicitly disable thinking.
- Because the benchmarks above are vendor-reported (with some internal runs noted), readers should treat real-world coding and CAD performance as needing independent verification over time.
