# Research Notes: OpenAI Discloses Seven Internal Star-Series AI Models in Jagged Frontier Update

- **Slug:** `2026-12-28_openai-jagged-frontier-star-models`
- **Topic:** OpenAI's December 2026 interim update to *Research acceleration: The jagged frontier* disclosing seven previously unreleased internal star-series models and revised OpenAI ECI (OECI) capability growth metrics
- **Category:** `Artificial Intelligence`
- **Primary Audience:** `Advanced` (senior engineers, ML researchers, and AI systems/evaluation specialists)
- **Credibility Status:** `Confirmed` (official OpenAI research report update, cross-checked against two independent secondary tech news reports)
- **Template Suggestion:** `templates/14-industry-analysis.md`

## Dates
- **Original Report Publication Date:** November 2026 (initial release of *Research acceleration: The jagged frontier*)
- **Interim Update Publication Date:** `2026-12-23`
- **Event / Evaluation Date Range:** January 2026 – November 2026 (internal model checkpoints recorded across 2026, e.g., Altair on 2026-01-19, Capella in June 2026, Gacrux on 2026-11-09)
- **Discovery Date:** `2026-12-28`

## Canonical Source Links
1. **Primary (Official):** https://openai.com/index/research-acceleration-jagged-frontier/
2. **Secondary (Cross-Check 1):** https://mlq.ai/news/openai-says-its-capability-score-rose-22-points-in-2026-up-from-9-in-2025/
3. **Secondary (Cross-Check 2):** https://www.aitimes.com/news/articleView.html?idxno=218861

## Verified Facts (Strictly Separated from Analysis)

| Claim | Primary Source URL | Cross-Check URL |
| --- | --- | --- |
| On December 23, 2026, OpenAI published an interim update to its report *"Research acceleration: The jagged frontier"*. | https://openai.com/index/research-acceleration-jagged-frontier/ | https://mlq.ai/news/openai-says-its-capability-score-rose-22-points-in-2026-up-from-9-in-2025/ |
| OpenAI disclosed performance evaluations for seven previously unreleased internal research models named alphabetically after prominent stars: **Altair, Bellatrix, Capella, Deneb, Electra, Fomalhaut, and Gacrux**. | https://openai.com/index/research-acceleration-jagged-frontier/ | https://www.aitimes.com/news/articleView.html?idxno=218861 |
| Approximate evaluation timeline of the seven internal checkpoints across 2026: **Altair** (January; 2026-01-19), **Bellatrix** (April), **Capella** (June), **Deneb** (July), **Electra** (August), **Fomalhaut** (October), and **Gacrux** (November; 2026-11-09). | https://mlq.ai/news/openai-says-its-capability-score-rose-22-points-in-2026-up-from-9-in-2025/ | https://www.aitimes.com/news/articleView.html?idxno=218861 |
| OpenAI tracks these checkpoints using **OECI (OpenAI Effective Capabilities Index / OpenAI ECI)**, an aggregate internal capability metric adapted from Epoch AI's Epoch Capabilities Index framework. | https://openai.com/index/research-acceleration-jagged-frontier/ | https://www.aitimes.com/news/articleView.html?idxno=218861 |
| On this index, OpenAI's measured capability score rose by approximately **9 points in 2025** and accelerated to approximately **22 points in 2026**. | https://openai.com/index/research-acceleration-jagged-frontier/ | https://mlq.ai/news/openai-says-its-capability-score-rose-22-points-in-2026-up-from-9-in-2025/ |
| Reported checkpoint scores include **Altair: 155.7** (Jan 19, 2026), **Capella: 167.6** (June 2026), and **Gacrux: 176.3** (Nov 9, 2026). | https://mlq.ai/news/openai-says-its-capability-score-rose-22-points-in-2026-up-from-9-in-2025/ | https://www.aitimes.com/news/articleView.html?idxno=218861 |
| The baseline November 2026 report examined how AI coding agents accelerate internal R&D, noting that capabilities remain uneven ("jagged") across engineering and reasoning workloads rather than improving uniformly. | https://openai.com/index/research-acceleration-jagged-frontier/ | https://www.aitimes.com/news/articleView.html?idxno=218861 |

## Analysis (Interpretation & Context — Not Raw Fact)
- **What this reveals about the lab-vs-public gap:** Public benchmarks and API releases only show a delayed, safety-filtered snapshot of frontier progress. Disclosing seven star-series internal checkpoints shows that OpenAI's private research frontier ran ahead of public model availability throughout 2026 by weeks to months.
- **Why the 9 → 22 point acceleration matters:** Even accounting for internal index methodology, a >2× increase in annual aggregate capability gain coincides with labs heavily deploying internal coding agents for R&D acceleration. For senior engineers and AI safety researchers, this matters because governance, evaluation harnesses, and deployment timelines calibrated to 2025 progress rates can quickly fall behind.
- **Why it is still a "jagged frontier":** A single scalar index like OECI compresses diverse strengths and failure modes into one curve. Models can post steep gains on verifiable coding/math benchmarks while still exhibiting uneven reliability on long-horizon, ambiguous, or adversarial tasks.

## Caveats & Unknowns
- **Proprietary metric limitations:** OECI is an OpenAI-internal adaptation of Epoch AI's framework; independent researchers cannot directly reproduce the scores without access to the underlying internal model weights, exact evaluation suites, and weighting formulas.
- **Self-reported data:** All checkpoint scores and internal timelines come from OpenAI's own research disclosure and have not been independently audited by a third party.
- **Exact scores for intermediate checkpoints:** Only selected checkpoint scores (`Altair: 155.7`, `Capella: 167.6`, `Gacrux: 176.3`) were directly corroborated across our search snippets; do **not** invent or speculate exact numeric OECI values for Bellatrix, Deneb, Electra, or Fomalhaut in the final post.
- **Do not conflate with public release dates:** These seven names are internal research aliases/checkpoints, not publicly launched products.
