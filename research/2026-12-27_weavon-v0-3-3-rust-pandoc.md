# Research Notes: Weavon v0.3.3 (Safe-Rust Drop-in Replacement for Pandoc 3.15)

- **Slug:** `2026-12-27_weavon-v0-3-3-rust-pandoc`
- **Domain:** Software Development
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed` (official GitHub release notes + repository API)
- **Event / Release Date:** `2026-12-27T04:32:19Z`
- **Research Date:** `2026-12-27T05:57:38Z`

## Primary Sources
1. GitHub Release v0.3.3: `https://github.com/weavon/weavon/releases/tag/v0.3.3`
2. Official Repository: `https://github.com/weavon/weavon`

## Verified Facts (Directly from Primary Sources)
- Weavon is a drop-in Pandoc 3.15 replacement written in safe Rust (Apache-2.0 / MIT dual-licensed in README, GitHub license metadata `Apache-2.0`).
- Current GitHub stats (checked via GitHub API on 2026-12-27): `1,433` stars, created `2026-11-09T20:51:25Z`, pushed `2026-12-27T05:55:38Z`.
- Release `v0.3.3` published `2026-12-27T04:32:19Z`.
- Stripped release binary size: `11.33 MB` on Apple silicon (down from 11.36 MB in v0.3.2) and `14.81 MB` on Linux x86-64 with glibc. Target: sub-10 MB on Apple silicon by `v0.4.0`.
- Built-in PDF engine requires no TeX / TeX Live installation.
- Native mode reads `67` format names and writes `86` (up from 56 and 83), including aliases.
- Recorded Pandoc 3.15 conformance checks: `67,395 / 67,395` conformance units (`67,262` byte-identical, `0` regressions), `468 / 468` Pandoc Lua 5.4 API names.
- Key v0.3.3 additions:
  - `weavon pdf sign` (PAdES B-B signatures with ECDSA P-384 / Ed25519) & `weavon check FILE --signatures`
  - `weavon setup git` for merging text changes in Word files inside Git
  - `weavon check FILE --citations` for missing references and quote checks
  - Improved Arabic shaping in the built-in PDF engine
  - Improved redaction across text, DOCX, and PDF
- Other native capabilities noted in README/repo description: Lua 5.4, citeproc, RAG chunker, diff, lint, WebAssembly filters.

## Analysis (Separate from Facts)
- **Why it matters:** Replacing Pandoc + multi-gigabyte TeX Live containers with a single ~11–15 MB Rust binary drastically simplifies CI/CD documentation pipelines, Docker images, and local developer workflows.
- **Regional relevance:** Improved Arabic shaping in the built-in PDF engine is also a practical signal for RTL/Persian document tooling.
- **Caveat:** While conformance test numbers are high (reported by the project itself), teams with heavy custom LaTeX macros/packages should still test before replacing TeX Live entirely.
