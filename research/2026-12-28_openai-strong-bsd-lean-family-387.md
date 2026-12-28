# Research Notes: OpenAI Strong BSD Manuscripts & Lean Formalizations (`openai/math` PR #11)

- **Slug:** `2026-12-28_openai-strong-bsd-lean-family-387`
- **Title:** OpenAI Publishes Strong Birch and Swinnerton-Dyer Conjecture Manuscripts and Lean Formalizations in `openai/math`
- **Category:** `Artificial Intelligence`
- **Primary Audience:** `Advanced`
- **Credibility Status:** `Confirmed` (confirmed official release of the manuscripts and Lean formalizations on GitHub, plus confirmed independent Lean verification of the *earlier* Dec 19 weak BSD scope; the mathematical validity of the full strong BSD claims and Millennium Prize recognition remain **unverified by peer review**).
- **Recommended Template:** `Industry Analysis` / `Technical Explainer`
- **Original Publication Date:** `2026-12-27` (PR #11 merged `2026-12-27T07:10:01Z`; commit `2026-12-27T06:53:23Z` titled *"Add December 25 mathematics manuscripts and Lean formalizations"*)
- **Event Date:** `2026-12-25` (manuscript date for family 387) / `2026-12-27` (public merge to `main`)

---

## 1. Verified Facts (Strictly Separated from Analysis)

| Claim | Primary Source URL | Cross-Check / Secondary Source URL |
| :--- | :--- | :--- |
| On December 27, 2026 at `07:10:01Z`, OpenAI merged Pull Request #11 (`openai/codex/update-12-25`) into `openai/math` (`22,226` stars as of `2026-12-28`). | https://github.com/openai/math/pull/11 | https://the-decoder.com/openai-claims-its-internal-ai-model-has-cracked-another-major-unsolved-problem-in-mathematics/ |
| PR #11 adds **8 manuscripts** and their **Lean formalizations** under **family 387**, claiming the full (strong) Birch and Swinnerton-Dyer (BSD) formula for both **elliptic curves over ℚ** (Paper V, Theorem 1.1) and **abelian varieties over number fields** (Paper VII, Theorem 1.1). | https://github.com/openai/math/pull/11 | https://github.com/openai/math/blob/main/lean/ComparatorChallenges/NumberFieldBSD.lean |
| Family 387 links **11 Comparator challenge statements** in `lean/docs/387.md`, including `NumberFieldBSD.lean`, `StrongBSD.lean`, `FCStrongBSD.lean`, `EquivariantBSDRank.lean`, `KatoMainConjecture.lean`, `EllipticCurveRiemannHypothesis.lean`, and `PrescribedSha.lean`. | https://github.com/openai/math/pull/11 | https://github.com/openai/math/blob/main/lean/ComparatorChallenges/NumberFieldBSD.lean |
| The strong BSD claim asserts that at `s = 1`, the order of vanishing of the Hasse–Weil `L`-function equals the Mordell–Weil rank, **and** its leading Taylor coefficient matches the predicted arithmetic value. | https://github.com/openai/math/pull/11 | https://the-decoder.com/openai-claims-its-internal-ai-model-has-cracked-another-major-unsolved-problem-in-mathematics/ |
| OpenAI explicitly notes two scope caveats inside PR #11: (1) for Artin twists, the formal statement gives only the order of vanishing at `s = 1`; (2) the cyclotomic length formula uses zeta classes characterized by their periods, and identifying these with Kato’s original classes relies on comparison results **outside Lean**. | https://github.com/openai/math/pull/11 | — |
| PR #11 also edits the earlier December 19 finiteness paper with a correction to **Proposition 18.3 (p. 479)**, bounding the generator count separately from the size of the station list (theorem statement unchanged). | https://github.com/openai/math/pull/11 | — |
| Earlier, OpenAI merged PR #10 (`2026-12-20T01:19:35Z`) releasing **family 386** (December 19 manuscripts for the *weak* BSD rank conjecture over ℚ and related results). | https://github.com/openai/math/pull/11 | https://math.mit.edu/~drew/openai-bsd/ |
| MIT Senior Research Scientist **Andrew V. Sutherland** independently ran verification checks on OpenAI's commit `25d68c071b48` (scope document **386**, *weak* BSD only) using **Lean v4.34.1**, **Mathlib v4.34.1**, and standard axioms (`propext`, `Classical.choice`, `Quot.sound`). As of `2026-12-24 04:33 UTC`, **all 48 of 48 checks passed**. | https://math.mit.edu/~drew/openai-bsd/ | https://the-decoder.com/openai-claims-its-internal-ai-model-has-cracked-another-major-unsolved-problem-in-mathematics/ |

---

## 2. Canonical Source Links (All Verified HTTP 200)

1. `https://github.com/openai/math/pull/11` (Primary — official OpenAI PR #11)
2. `https://github.com/openai/math/blob/main/lean/ComparatorChallenges/NumberFieldBSD.lean` (Primary — Lean formal statement)
3. `https://math.mit.edu/~drew/openai-bsd/` (Primary independent check — Andrew V. Sutherland, MIT)
4. `https://the-decoder.com/openai-claims-its-internal-ai-model-has-cracked-another-major-unsolved-problem-in-mathematics/` (Secondary — tech/AI news coverage)

---

## 3. Analysis (Separated from Facts — Editorial Interpretation)

- **Why it matters for advanced AI & formal-methods engineers:** Most AI math headlines rely on hand-wavy benchmark claims. Here, the workflow itself is shifting: OpenAI is shipping manuscripts paired with Lean 4.34.1 Comparator challenges so external researchers can mechanically check axiom hygiene (`propext`, `Classical.choice`, `Quot.sound`) and formal theorem statements within days.
- **Why the distinction between family 386 and 387 matters:** Readers must **not** conflate the two. MIT's `48/48` passed check covers **family 386 (weak BSD / rank equality)** at commit `25d68c071b48`. The newly merged **family 387 (strong BSD / leading Taylor coefficient, abelian varieties over number fields)** is fresh as of Dec 27, 2026 and has not yet completed equivalent independent community verification.
- **Formal check ≠ consensus proof:** Passing Lean checks confirms internal logical consistency relative to the formalized definitions—it does not guarantee the definitions match the classical conjectures in full generality, nor does it replace human peer review or Clay Mathematics Institute recognition (especially where PR #11 explicitly notes comparison results outside Lean).

---

## 4. Caveats, Unknowns & Balance Notes

- **Do NOT claim** that the Clay Mathematics Institute has awarded the Millennium Prize or officially declared BSD solved.
- **Do NOT claim** that MIT's Andrew V. Sutherland has already finished verifying family 387 (`strong BSD`); his page timestamp (`2026-12-24 04:33 UTC`) confirms `48/48` checks on **family 386 (`weak BSD`)**.
- **Balance check:** Covers `Artificial Intelligence` (under-represented at 23.3% vs 25–30% target) and `Advanced` audience (critically under-represented at 3.3% = 1/30 posts).
