# Research Notes: Google Gemini Helium for Cyber

- **Slug:** `2026-12-25_google-gemini-helium-for-cyber`
- **Category:** `Cybersecurity & Privacy`
- **Audience:** `Intermediate`
- **Credibility:** `Confirmed`
- **Event Date:** `2026-12-24`
- **Publication Date:** `2026-12-24`
- **Primary Sources:**
  - Official Google Blog: `https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/`
  - The Decoder Coverage: `https://the-decoder.com/`

## Verified Facts
1. Google DeepMind released **Gemini Helium for cyber**, a specialized defensive cybersecurity AI model built on the efficient Gemini Helium architecture.
2. It is engineered for high-volume security tasks: automated vulnerability discovery, patch drafting, reviewing web security findings, and orchestrating parallel subagents.
3. On **CWE-Bench v2** (vulnerability patch generation), it achieved **70.5% Pass@1**, matching the larger Gemini Neon model (70.7%) at roughly half the cost.
4. On **WebExploitBench v1.2**, it scored **47.2%** vulnerability recall, while holding prompt injection attack success rate to **1.3%**.
5. Access is strictly gated through the Gemini Platform API to approved defenders enrolled in Google's **Fairwind Program**, with mandatory **30 days of logging** for compliance and abuse monitoring.

## Editorial Analysis (Why It Matters)
- Shifting high-volume vulnerability triage and patch generation to a smaller, cheaper tier lets security teams run continuous parallel audits without frontier-model API bills.
- Keeping offensive/dual-use capability gated behind vetted programs and mandatory logging shows how major labs are operationalizing controlled cyber-AI access.
