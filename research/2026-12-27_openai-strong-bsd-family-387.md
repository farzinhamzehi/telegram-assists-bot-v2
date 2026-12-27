# Research Notes: OpenAI Merges Family 387 Manuscripts and Lean Formalizations Claiming Strong Birch and Swinnerton-Dyer Formula

## Metadata
- **Slug:** `2026-12-27_openai-strong-bsd-family-387`
- **Title:** OpenAI Merges Family 387 Manuscripts and Lean Formalizations Claiming Strong Birch and Swinnerton-Dyer Formula
- **Category:** `Science & Emerging Technologies`
- **Primary Audience:** `Advanced` (1/30 = 3.3% in rolling 30-post window; balances heavy `Intermediate` share of 56.7%)
- **Credibility Status:** `Confirmed` *(strictly for the public repository release event via PR #11 on `openai/math` and the MIT/CMI statements; the underlying mathematical proofs in family 387 are **un-peer-reviewed preprints** and **have NOT yet been independently re-verified in Lean or accepted by the Clay Mathematics Institute**)*
- **Recommended Template:** `templates/06-technology-news.md` (Technical Explainer / Science & AI Intelligence framing)
- **Duplicate Check:** `python3 scripts/autonomous_ops.py --check-duplicate "2026-12-27_openai-strong-bsd-family-387" ...` -> `Unique topic` (exit code `0`)
- **Topic Radar Rank:** `#1` of `7` (`Priority: 5.0/5.0`) in `research/topic_radar.md`

## Publication Date vs. Event Date
- **Prior Baseline Event (Family 386 — weak BSD):** Dated `2026-12-19`; PR #10 merged to `openai/math` `main` at `2026-12-20T01:19:35Z` (commit `25d68c071b4859f800ddbe07a3d51f37830104d2`).
- **MIT Independent Lean Checks (Family 386):** Initial 48/48 checks completed `2026-12-20` (04:00–06:30 UTC); repeated under stricter isolated AWS-zone protocol `2026-12-24` (page last updated `2026-12-24 04:33 UTC`).
- **Quanta Magazine Coverage (Family 386):** Published `2026-12-21T16:20:49Z` (modified `2026-12-23T01:04:07Z`).
- **Clay Mathematics Institute Official Update (Family 386):** Published `2026-12-23`.
- **Family 387 Edition Date (Strong BSD):** Manuscript edition & `history.md` heading dated **`2026-12-25`**.
- **Family 387 Actual GitHub Publication / Merge Date:** PR `#11` (`Add December 25 mathematics manuscripts and Lean formalizations`) created `2026-12-27T07:08:38Z`, **merged `2026-12-27T07:10:01Z`** (`commit 0364b3e06d1c3b91010358658966a9ae79491f15` / `5fb5af031f96140e0879663415a68e2969072960`).
- **Selected Story Publication Date:** `2026-12-27` (merge date; edition date `2026-12-25`).
- **Selected Story Event Date:** `2026-12-27` (`PR #11` merged ~13.5 hours before discovery at `2026-12-27T20:36Z`).

---

## Verified Facts (Strictly Separated from Analysis)

| Claim | Primary Source URL | Cross-Check URL |
| --- | --- | --- |
| On `2026-12-27T07:10:01Z`, OpenAI merged PR #11 (`openai/codex/update-12-25`) into `openai/math:main`, adding `4,280,748` lines (`130` deletions) across `20,964` changed files. | https://github.com/openai/math/pull/11 | https://github.com/openai/math/commits/main.atom |
| Live GitHub metadata for `openai/math` as of `2026-12-27T20:37Z`: `22,195` stars, `2,345` forks, `Apache-2.0` license, `default_branch: main`, `pushed_at: 2026-12-27T07:10:02Z`. | https://github.com/openai/math | GitHub REST API (`api.github.com/repos/openai/math`) |
| `history.md` logs the Dec 25 edition as **family 387** (*The Birch and Swinnerton-Dyer conjecture for abelian varieties over number fields*), containing **8 new manuscripts** built on "synthetic arithmetic cohomology". | https://github.com/openai/math/blob/main/history.md | https://mlq.ai/news/openai-claims-full-birch-and-swinnerton-dyer-proof-leading-term-included/ |
| Family 387 claims that for every abelian variety $A$ over a number field $K$, the order of $L(A/K,s)$ at $s=1$ equals the rank $r$ of $A(K)$ and the leading Taylor coefficient $L^{(r)}(A/K,1)/r!$ equals the exact Birch and Swinnerton-Dyer formula (positive value involving period, regulator, order of finite Tate–Shafarevich group, Tamagawa numbers, and torsion orders of $A$ and its dual). | https://github.com/openai/math/blob/main/CONTENTS.md | https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/README.md |
| The abelian-varieties manuscript README explicitly states: *"Global meromorphic continuation and the functional equation remain open in general."* Theorem 1.1 only gives a single-valued holomorphic, nowhere-vanishing continuation of $L(A/K,s)/(s-1)^r$ to the union of $\operatorname{Re} s > 1$ with a disk about $1$. | https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/README.md | https://github.com/openai/math/blob/main/lean/ComparatorChallenges/NumberFieldBSD.lean |
| Family 387 **does** include Lean `v4.34.1` formalization files and 11 Comparator links in `lean/docs/387.md` (including `StrongBSD.lean`, `NumberFieldBSD.lean`, `FCStrongBSD.lean`, `EllipticCurveRiemannHypothesis.lean`, `SatoTate.lean`, `KatoMainConjecture.lean`). Both `StrongBSD.json` and `NumberFieldBSD.json` permit only standard axioms: `propext`, `Classical.choice`, `Quot.sound`. Solution files `MinimalEquation.lean` and `BirchSwinnertonDyer.lean` exist in `main` (HTTP 200) and close their theorem statements without trailing `sorry`. | https://github.com/openai/math/blob/main/lean/docs/387.md | https://github.com/openai/math/blob/main/lean/lean-toolchain |
| For `KatoMainConjecture.lean`, `lean/docs/387.md` explicitly notes that identifying its period-characterized zeta classes with Kato's original classes *"uses comparison results outside Lean."* | https://github.com/openai/math/blob/main/lean/docs/387.md | Directly verified in `lean/docs/387.md` |
| Family 387 includes a **one-sentence correction** to the Dec 19 *Finiteness of Tate–Shafarevich groups* paper (Proposition 18.3, p. 479: the moderateness bound at $S$ applies only to the station list; generator count logarithm is $O((\log d)^{18})$, fitting the Mid query budget). The theorem statement is unchanged. | https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/README.md | https://github.com/openai/math/blob/main/history.md |
| Repository README explicitly classifies the entire collection (`764` manuscripts / `382` families listed in README prior to latest update text) as *"raw research data, rather than polished academic papers"*, produced by an *"unnamed internal OpenAI model"* using on average 3 hours of ChatGPT Pro thinking compute per result across ~4,000 posed problems. | https://github.com/openai/math/blob/main/README.md | https://www.quantamagazine.org/updates/transformation/openai-claims-another-millennium-prize-problem/ |
| MIT Senior Research Scientist **Andrew V. Sutherland** independently verified **family 386** (at commit `25d68c071b48`, **NOT** family 387): **48 of 48 checks passed** (6 Comparator challenges × 8 checks each, Lean `v4.34.1`, Mathlib `v4.34.1`, axioms `propext`, `Classical.choice`, `Quot.sound`) on Dec 20 and repeated on Dec 24 on fresh isolated AWS machines in separate zones. Closure size for all 6 challenges: `19,775` modules, `2,937,788` lines (`2,266,284` code lines); `WeakBSD` alone: `14,694` modules, `2,088,968` lines (`1,623,746` code lines). | https://math.mit.edu/~drew/openai-bsd/ | https://www.quantamagazine.org/updates/transformation/openai-claims-another-millennium-prize-problem/ |
| Quanta Magazine (published Dec 21, 2026) reported the Dec 19 weak-BSD manuscript is `896` pages long with nearly `2.1 million` lines of Lean, using "arithmetic tensor geometry" drawing on Volker Strassen's late-1980s complexity-theory techniques. | https://www.quantamagazine.org/updates/transformation/openai-claims-another-millennium-prize-problem/ | https://math.mit.edu/~drew/openai-bsd/ |
| The **Clay Mathematics Institute (CMI)** issued an update on **`2026-12-23`** calling the Dec 19 BSD release *"an event of comparable importance"* to Levent Alpöge's Nov 20 Riemann Hypothesis announcement, stating: *"The journey from these announcements to the required state of rigorous human understanding will undoubtedly be arduous."* CMI reiterated that prize evaluation principles require both **correctness** and **broad acceptance that flows from understanding**, noting the *"unhurried nature of the evaluation process remains valuable."* | https://www.claymath.org/news/millennium-prize-problems-update-2/ | https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/ |
| Manuscript PDF sizes verified via GitHub REST API: `The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/paper.pdf` = `1,551,508` bytes (~1.55 MB); `The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/paper.pdf` = `1,075,386` bytes (~1.08 MB). | https://github.com/openai/math/pull/11 | GitHub REST API (`contents/preprints/...`) |

### Complete List of the 8 Family 387 Manuscripts (`2026-12-25` edition)
1. *Artin holomorphy and positive interpolation*
2. *Synthetic arithmetic cohomology I. Construction and Riemann–Roch*
3. *Synthetic arithmetic cohomology II. Comparison to Galois cohomology*
4. *Synthetic arithmetic cohomology III. Periods, heights and regulators*
5. *The strong Birch and Swinnerton-Dyer conjecture for elliptic curves over ℚ*
6. *Synthetic arithmetic cohomology IV. L-functions of abelian varieties*
7. *The Birch and Swinnerton-Dyer conjecture for abelian varieties over number fields*
8. *Artin twists and the equivariant Birch and Swinnerton-Dyer conjecture*

### Side-by-Side Comparison: Family 386 vs. Family 387

| Aspect | Family 386 (Dec 19 / PR #10) | Family 387 (Dec 25 edition / PR #11 Dec 27) |
| --- | --- | --- |
| Scope | Weak BSD rank over $\mathbb{Q}$ (leading term left undetermined in general), Tate–Shafarevich finiteness, RH for elliptic curves over $\mathbb{Q}$ & symmetric powers, Tate conjecture for divisors | Strong BSD leading-coefficient formula for elliptic curves over $\mathbb{Q}$ AND abelian varieties over number fields; Artin twists (order only, not twisted leading coeff.); Sato–Tate; prescribed $\mathrm{Sha}$ |
| Manuscripts added | 4 | 8 (+ 1-sentence correction to Dec 19 finiteness paper) |
| PR scale | Commit `25d68c071b48` (merged `2026-12-20T01:19:35Z`) | PR #11: `4,280,748` additions, `20,964` changed files (merged `2026-12-27T07:10:01Z`) |
| Lean formalization in repo | Yes (Lean `v4.34.1`, Mathlib `v4.34.1`) | Yes (Lean `v4.34.1`, 11 Comparator links in `lean/docs/387.md`) |
| Independent MIT re-verification | **Yes** — 48/48 checks passed (`2026-12-20` & `2026-12-24`) | **No** — not yet covered on Andrew Sutherland's verification page (last updated `2026-12-24 04:33 UTC`) |
| Human peer review / CMI status | Not peer-reviewed; acknowledged as pending arduous scrutiny (`2026-12-23`) | Not peer-reviewed; not yet referenced by CMI |

---

## Analysis & Technical Context (Strictly Separated from Facts)

- **Why this matters for advanced readers (AI + Formal Verification + Mathematics):** The jump from PR #10 (Dec 20) to PR #11 (Dec 27) — **4.28 million lines added in a single week** — marks a qualitative inflection point in automated mathematical research. Rather than isolated lemmas, OpenAI's internal model is producing entire interdependent frameworks (*arithmetic tensor geometry*, then *synthetic arithmetic cohomology*) paired directly with Lean 4 formalizations and Comparator challenge specs.
- **Why kernel verification ≠ "Millennium Prize solved":** Even once Lean checks pass on an isolated machine (as Sutherland already demonstrated for family 386), two independent verification gaps remain for family 387:
  1. **Specification fidelity & independent replay:** Third-party mathematicians must independently compile/export `StrongBSD.lean` and `NumberFieldBSD.lean` against Mathlib-only definitions — confirming both that no hidden axioms/bypass exist and that the formalized definitions match the classical conjectures (e.g., notice `lean/docs/387.md`'s explicit boundary on `KatoMainConjecture.lean` and the abelian-variety README's note that global meromorphic continuation and the functional equation remain open in general).
  2. **Human conceptual understanding:** As CMI explicitly stressed on Dec 23, formal proof checking confirms syntactic validity inside an axiom system, whereas mathematical progress — and the Millennium Prize rules — require human scrutiny, refereed publication, and broad understanding of *why* the theorem holds.
- **Notable editorial signal:** Secondary outlets (e.g., some summaries of the Dec 25 update) risk conflating family 387 as lacking Lean formalizations; checking `openai/math` directly shows PR #11 *explicitly includes* Lean formalizations (`lean/docs/387.md`, `MinimalEquation.lean`, `BirchSwinnertonDyer.lean`), making the accurate distinction: **formalized in repo, NOT yet independently re-verified by MIT/Sutherland or peer-reviewed.**
- **Connection to CodeHub's recent history:** Zero duplicate with `2026-12-27_mit-quantum-cantilever` (MIT physics experiment, Dec 7) or any prior OpenAI post (`gpt-6-2-cyber`, `fermion-neutrino-2`). Directly lifts `Science & Emerging Technologies` (currently 3.3%) and `Advanced` audience (currently 3.3%).

---

## Explicit Caveats & Editorial Guardrails
1. **DO NOT** write that OpenAI *"solved"* or *"proved"* the Birch and Swinnerton-Dyer conjecture or *"won the $1M Millennium Prize."* Use precise attribution: **«ادعای اثبات»** / **«انتشار نسخه‌های پیش‌چاپ و کدهای رسمی‌سازی‌شدهٔ Lean»** / **«هنوز داوری همتا نشده»**.
2. **DO NOT** state that Andrew Sutherland or MIT verified **family 387** (`StrongBSD.lean` / `NumberFieldBSD.lean`). Sutherland's 48/48 checks apply strictly to **family 386** (commit `25d68c071b48`, Dec 19 weak BSD & related challenges).
3. **DO** note the open gap directly stated in OpenAI's own README: global meromorphic continuation and the functional equation for general abelian varieties over number fields remain open.
4. **DO** note that the collection itself explicitly warns it is *"raw research data"* and already required a one-sentence correction to Proposition 18.3 of the Dec 19 finiteness paper (though the theorem statement was unchanged).
5. **DO NOT** claim exact total PDF page counts for the 8 new Dec 25 manuscripts (only exact PR diff lines `4,280,748`, `20,964` files, and the `896` pages / `~2.1M` Lean lines reported for the Dec 19 weak-BSD manuscript were verified).
6. **Note on `openai/math` README:** The README still displays `764 manuscripts / 382 families`, which lags behind the newly added families 386 and 387; avoid citing that stale aggregate count as the post-PR #11 total.

---

## Canonical Verified Source Links
- Primary (PR #11 merge, `2026-12-27T07:10:01Z`): `https://github.com/openai/math/pull/11`
- Primary (`history.md`): `https://github.com/openai/math/blob/main/history.md`
- Primary (Lean scope for family 387): `https://github.com/openai/math/blob/main/lean/docs/387.md`
- Primary (Abelian varieties README): `https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/README.md`
- Primary (Strong BSD over Q README): `https://github.com/openai/math/blob/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/README.md`
- Institutional Verification (MIT — Andrew V. Sutherland, family 386): `https://math.mit.edu/~drew/openai-bsd/`
- Institutional Statement (Clay Mathematics Institute, `2026-12-23`): `https://www.claymath.org/news/millennium-prize-problems-update-2/`
- Secondary Coverage (Quanta Magazine, `2026-12-21`): `https://www.quantamagazine.org/updates/transformation/openai-claims-another-millennium-prize-problem/`
- Secondary Coverage (MLQ.ai, family 387): `https://mlq.ai/news/openai-claims-full-birch-and-swinnerton-dyer-proof-leading-term-included/`
