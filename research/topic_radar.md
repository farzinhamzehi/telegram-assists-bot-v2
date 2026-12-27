# CodeHub Topic Radar (`research/topic_radar.md`)

- **Eligible Ranked Stories:** 7
- **Filtered / Held Back (Low-Value, Stale, or Unverified):** 0
- **Duplicates Merged:** 0

## Ranked Editorial Candidates

### 1. OpenAI Merges Family 387 Manuscripts and Lean Formalizations Claiming Strong Birch and Swinnerton-Dyer Formula (Priority: 5.0/5.0)
- **Category:** Science & Emerging Technologies | **Target Audience:** `Advanced` | **Format:** Technical Explainer
- **Dates:** Published `2026-12-27` | Discovered `2026-12-27`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** On Dec 27 (07:10 UTC), OpenAI merged PR #11 into openai/math adding 4,280,748 lines across 20,964 files for its Dec 25-dated family 387 release: eight manuscripts and Lean v4.34.1 formalizations claiming the strong Birch and Swinnerton-Dyer leading-coefficient formula for abelian varieties over number fields, plus a one-sentence correction to its Dec 19 Tate-Shafarevich finiteness paper.
- **Why It Matters:** Extends OpenAI's Dec 19 weak-BSD rank claim (independently checked in 48/48 Lean checks by MIT's Andrew Sutherland) to the full leading-term formula using 'synthetic arithmetic cohomology', while highlighting the crucial gap between formal Lean checking, independent re-verification (not yet done for family 387), and the Clay Mathematics Institute's peer-review bar.
- **Editorial Angle:** Frame strictly as a verified repository release of un-peer-reviewed claims: contrast family 386's 48/48 independent MIT Lean checks against family 387's newly merged, not-yet-independently-checked Lean files, note that global meromorphic continuation and the functional equation remain open in general, and quote CMI's Dec 23 statement.
- **Sources:** https://github.com/openai/math/pull/11, https://github.com/openai/math/blob/main/history.md, https://github.com/openai/math/blob/main/lean/docs/387.md, https://math.mit.edu/~drew/openai-bsd/, https://www.claymath.org/news/millennium-prize-problems-update-2/, https://www.quantamagazine.org/updates/transformation/openai-claims-another-millennium-prize-problem/, https://mlq.ai/news/openai-claims-full-birch-and-swinnerton-dyer-proof-leading-term-included/

### 2. Blackboard Pulls SaaS LMS Offline Globally After Confirming Unauthorized Access (Priority: 4.45/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `General technology audience` | **Format:** Security Alert
- **Dates:** Published `2026-12-26` | Discovered `2026-12-27`
- **Scores:** Importance `4/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** Blackboard took its SaaS Learning Management System offline globally after detecting unauthorized access affecting an isolated subset of customers, with staggered restoration over 24-36 hours.
- **Why It Matters:** Demonstrates SaaS blast-radius disruption across universities during exam prep and grading; deprioritized because Cybersecurity & Privacy is already over-represented (20%) and Springer Nature outage was covered recently.
- **Editorial Angle:** Focus on precautionary global SaaS shutdowns and phishing precautions for students and IT admins.
- **Sources:** https://status.blackboard.com/, https://casrai.org/news/blackboard-unauthorised-access-restoration-24-36-hours-2026

### 3. SoftBank Pauses SB Energy U.S. IPO, Stalling Contingent $1.5B Nvidia Stock Purchase (Priority: 4.23/5.0)
- **Category:** Technology Companies & Industry | **Target Audience:** `General technology audience` | **Format:** Industry Analysis
- **Dates:** Published `2026-12-27` | Discovered `2026-12-27`
- **Scores:** Importance `4/5`, Recency `5/5`, Credibility `Reported`
- **Summary:** SoftBank indefinitely paused SB Energy's U.S. IPO amid tightening financing and valuation pushback, stalling a contingent $1.5B Nvidia share purchase tied to AI data-center power buildouts.
- **Why It Matters:** Highlights mounting public-market skepticism toward debt- and equity-heavy mega-scale AI infrastructure financing heading into 2027.
- **Editorial Angle:** Connect the pause to 2026 Big Tech capex scrutiny; note category was just covered in the immediately preceding post.
- **Sources:** https://mlq.ai/news/softbank-pauses-sb-energy-ipo-stalling-15b-nvidia-share-purchase/

### 4. OpenAI Mandates Approved Safety Cases Enforced by Control Room for All Research Inference (Priority: 4.15/5.0)
- **Category:** Artificial Intelligence | **Target Audience:** `Intermediate` | **Format:** Industry Analysis
- **Dates:** Published `2026-12-22` | Discovered `2026-12-27`
- **Scores:** Importance `4/5`, Recency `4/5`, Credibility `Confirmed`
- **Summary:** OpenAI announced that every internal research workload involving inference must carry an approved safety case covering alignment, containment, and monitoring, automatically enforced by its fail-closed Control Room infrastructure (designed to halt model output within ~35 seconds).
- **Why It Matters:** Signals frontier AI labs moving from informal pre-deployment evals to continuous runtime governance infrastructure after 41 logged model-output pauses between September and November 2026.
- **Editorial Angle:** Break down the three-pillar safety case architecture (alignment, containment, monitoring) and fail-closed Control Room gating for AI engineering teams.
- **Sources:** https://openai.com/index/openai-safety-cases-update/

### 5. OpenAI Launches Voyager Invite-Only Preview Featuring GPT-Ada Frontier Reasoning Model (Priority: 3.85/5.0)
- **Category:** Artificial Intelligence | **Target Audience:** `General technology audience` | **Format:** Breaking Tech News
- **Dates:** Published `2026-12-21` | Discovered `2026-12-27`
- **Scores:** Importance `4/5`, Recency `3/5`, Credibility `Confirmed`
- **Summary:** OpenAI launched Voyager, an invite-only program for enterprises and research institutions built around GPT-Ada, targeting long-running scientific, quantum physics, chip design, robotics, and coding workloads.
- **Why It Matters:** Illustrates frontier labs segmenting ultra-long-horizon reasoning models into restricted enterprise/research tiers rather than general consumer chat releases.
- **Editorial Angle:** Explain why frontier labs are gating specialized scientific reasoning tiers behind invite-only enterprise previews.
- **Sources:** https://community.openai.com/t/introducing-openai-voyager-and-gpt-ada/1444596

### 6. Tencent Hunyuan Releases Hy World 3 Editable 3D World Model Outscoring Marble 1.1-Plus (Priority: 3.85/5.0)
- **Category:** Artificial Intelligence | **Target Audience:** `Intermediate` | **Format:** Technical Explainer
- **Dates:** Published `2026-12-21` | Discovered `2026-12-27`
- **Scores:** Importance `4/5`, Recency `3/5`, Credibility `Confirmed`
- **Summary:** Tencent's Hunyuan 3D team introduced Hy World 3, combining 8K panorama generation, 3D Gaussian Splatting reconstruction, and an agent-assisted Composer that exports editable Blender scenes.
- **Why It Matters:** Moves world models from passive video demos toward editable 3D game-development assets, outscoring Marble 1.1-Plus (3.07 vs 2.67/5) in human art-rater evaluations.
- **Editorial Angle:** Analyze the Generator-Reconstructor-Composer workflow for practical indie 3D prototyping.
- **Sources:** https://mlq.ai/news/tencents-hy-world-3-builds-editable-3d-worlds-tops-marble-with-raters/

### 7. pydantic/monty Crosses 10,445 GitHub Stars as Rust-Based Python Sandbox for AI Agents (Priority: 3.6/5.0)
- **Category:** Software Development & Programming | **Target Audience:** `Intermediate` | **Format:** Open-Source Spotlight
- **Dates:** Published `2026-12-27` | Discovered `2026-12-27`
- **Scores:** Importance `3/5`, Recency `4/5`, Credibility `Confirmed`
- **Summary:** MIT-licensed pydantic/monty reached 10,445 GitHub stars (628 forks) with active pushes on Dec 27 and v1.8.0-beta.4 released Dec 18, offering a memory-safe Rust Python sandbox designed for untrusted AI-generated code.
- **Why It Matters:** Addresses safe execution of agent-generated Python without container overhead; deprioritized now because Software Development & Programming is already over-represented (26.7%).
- **Editorial Angle:** Explain why lightweight language-level sandboxes written in Rust complement Docker/microVMs for coding agents.
- **Sources:** https://github.com/pydantic/monty, https://github.com/pydantic/monty/releases/tag/v1.8.0-beta.4
