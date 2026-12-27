# Research Notes: Anthropic Rattle (`anthropics/rattle`)

- **Slug:** `2026-12-25_anthropic-rattle-verified-language`
- **Domain:** Software Development
- **Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`
- **Original Publication Date:** `2026-12-17` (GitHub repository created `2026-12-17T15:10:54Z`)
- **Verification Date:** `2026-12-25`

## Primary Sources

- [GitHub Repository — anthropics/rattle](https://github.com/anthropics/rattle)
  - Live GitHub API metrics (2026-12-25): `32,988` stars, `2,763` forks, primary language `Rust`, license `Apache-2.0`.
  - Last pushed: `2026-12-17T18:59:46Z`.

## Confirmed Facts

1. **Purpose:** Anthropic released Rattle as a Rust-like, dependently-typed programming language aimed at end-to-end formal verification of general-purpose programs down to executable bytes running on x86-64 Linux.
2. **Three Repository Artifacts:**
   - `rattle/`: compiler, program logic, standard library, and examples (including a verified expression compiler and a verified `zlib` decompressor).
   - `antt/`: AnTT, a dependent type theory and proof assistant where contracts and proofs are written.
   - `x86-model/`: formal model of x86 processors and Linux processes (in Lean and AnTT).
3. **Contracts & Performance Goals:**
   - Functions declare `requires` and `ensures` contracts in AnTT; callers prove preconditions so the compiler can safely omit runtime checks such as `Vec` bounds checks.
   - Design targets: 10x faster debug builds than Rust, under 100 ms incremental edit-to-binary builds, and a verified self-hosted O3 backend competitive with LLVM O3.
4. **LLM-Era Rationale:** The README states formal verification is critical when LLMs write most code, allowing smarter models to assist with mechanizing proofs.
5. **Explicit Limitations / Caveats:**
   - Marked as a **research preview**, **not maintained**, and **not accepting contributions**.
   - **Not security audited**; explicitly warns against production deployment or verifying untrusted code.
   - The frontend lowering from Rattle source to MIR is currently part of the trusted computing base (not yet formally defined).

## Analysis (Separated from Facts)

- **Why It Matters:** As coding agents generate much larger volumes of pull requests, human code review and unit tests become bottlenecks. Rattle offers a concrete blueprint for replacing "trust the test suite" with machine-verified contracts, even though Rattle itself is strictly an experimental artifact today.
