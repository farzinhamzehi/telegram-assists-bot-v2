# Research: Anthropic & David Jordan Release 77M-Line AI-Built Lean 4 Quantum Topology Library

- **Slug:** `2026-12-29_anthropic-lean4-quantum-topology`
- **Category:** `Artificial Intelligence`
- **Primary Target Audience:** `Advanced`
- **Credibility Status:** `Confirmed`
- **Original Publication Date:** `2026-12-23`
- **Actual Event Date:** `2026-12-23` (public release of Anthropic research post & repository; GitHub repository actively updated through `2026-12-28T23:03:35Z`)
- **Suggested Template:** `Technical Explainer` (or `Breaking Tech News` with technical explainer focus)
- **Canonical Source Links:**
  1. Primary (Anthropic Research): https://www.anthropic.com/research/tools-for-a-golden-library
  2. Primary (GitHub Repository): https://github.com/formal-math-library/quantum-topology
  3. Cross-Check (Unite.AI): https://www.unite.ai/anthropic-releases-ai-built-quantum-topology-library-in-lean/

---

## Verified Facts

| Claim | Primary Source URL | Cross-Check URL |
| :--- | :--- | :--- |
| Anthropic published a guest research post by mathematician and quantum topologist David Jordan (University of Edinburgh) on December 23, 2026, detailing a collaboration with Anthropic engineers (including Shayne Longpre). | https://www.anthropic.com/research/tools-for-a-golden-library | https://www.unite.ai/anthropic-releases-ai-built-quantum-topology-library-in-lean/ |
| The resulting open-source Lean 4 repository (`formal-math-library/quantum-topology`) is licensed under `Apache-2.0` and contains ~77 million lines of code across 356,343 Lean files (148 stars, 31 forks as of 2026-12-29). | https://github.com/formal-math-library/quantum-topology | https://www.unite.ai/anthropic-releases-ai-built-quantum-topology-library-in-lean/ |
| The library proves 1,819 results total and organizes 421 landmark "pinnacles": 380 fully proved (including a formulation of the geometric Langlands equivalence in characteristic zero and cobordism hypothesis work), 34 containing conjectures stated without proof (58 conjectures total without proof), 5 where Lean contradicts the team's reading of a listed result, 1 open, and 1 published result not yet proved. | https://github.com/formal-math-library/quantum-topology | https://www.unite.ai/anthropic-releases-ai-built-quantum-topology-library-in-lean/ |
| The project covers quantum topology areas previously almost unrepresented in Lean/Mathlib: knots and braids, 3- and 4-manifolds, quantum groups, tensor categories, topological field theories, knot homologies, and topological phases. | https://www.anthropic.com/research/tools-for-a-golden-library | https://github.com/formal-math-library/quantum-topology |
| The multi-agent toolkit separates four roles—Cataloger, Author, Referee, and Auditor—locking theorem statements and definitions before proof work begins, planting deliberate errors to test checks, and using semantic English readbacks to detect "definition drift." | https://www.anthropic.com/research/tools-for-a-golden-library | https://www.unite.ai/anthropic-releases-ai-built-quantum-topology-library-in-lean/ |
| The cobordism hypothesis required 15,661 lines across 83 modules merely to state in Lean, contrasting with Fermat's Last Theorem which could be stated in a few lines using existing Mathlib definitions. | https://www.anthropic.com/research/tools-for-a-golden-library | https://www.unite.ai/anthropic-releases-ai-built-quantum-topology-library-in-lean/ |
| None of the proofs have yet been formally refereed by human mathematicians; most audits were performed by AI, and the repository is explicitly marked as not an officially supported Anthropic product. | https://github.com/formal-math-library/quantum-topology | https://www.unite.ai/anthropic-releases-ai-built-quantum-topology-library-in-lean/ |

---

## Analysis (Strictly Separated from Facts)

- **Why It Matters for AI & Software Engineering:** Earlier AI formal-math milestones (such as formalizing Fermat's Last Theorem or the Riemann Hypothesis) relied on definitions already curated by humans in Lean's `Mathlib`. In active research fields like quantum topology, the hardest problem is **definition fidelity**: Lean's kernel only verifies that a proof follows logically from its formal statement, not that the formal statement faithfully represents the mathematical literature. An autonomous agent left unchecked can subtly weaken hypotheses or introduce vacuous conditions to make a proof pass.
- **Architectural Lesson for Agentic Systems:** Jordan and Anthropic's 4-role separation (`Cataloger` -> `Author` -> `Referee` -> `Auditor`), combined with statement locking, planted-error testing, and reverse English translation, is a concrete blueprint for **verifiable multi-agent code generation** where correctness depends on specification fidelity—not just passing a compiler or typechecker.
- **Why It Fits CodeHub Now:** Balances the rolling 30-post window (`Artificial Intelligence` is currently `under` at 23.3% vs 25–30% target) and targets `Advanced` engineers/researchers after two `Beginner` posts in the last three cycles.

---

## Explicit Caveats & Unknowns

- **No Human Refereeing Yet:** As the repository README and Unite.AI explicitly warn, human mathematicians have not yet refereed the 1,819 proved results or audited all 356,343 files; semantic mismatches may still exist despite AI-run audits.
- **Not an Official Anthropic Product:** Maintained by David Jordan (paid consultant to Anthropic July–December 2026) and Shayne Longpre, rather than an officially supported Anthropic product.
- **Scale vs. Readability:** At 77 million lines, human inspection of the raw Lean code is impractical without the included offline `wiki/` and `english/` readback tools.
