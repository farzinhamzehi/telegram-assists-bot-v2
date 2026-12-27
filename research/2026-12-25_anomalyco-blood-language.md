# Research Notes: Blood (`anomalyco/blood`)

- **Slug:** `2026-12-25_anomalyco-blood-language`
- **Category / Domain:** Software Development
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`
- **Discovery Date:** `2026-12-25`
- **Original Publication / Launch Date:** `2026-12-12` (GitHub repository created)
- **Latest Release Date:** `2026-12-25` (`v0.0.23` published `2026-12-25T08:48:55Z`)

## Verified Primary Sources
- GitHub Repository: https://github.com/anomalyco/blood
- Official Website: https://blood-lang.org
- Latest Release (`v0.0.23`): https://github.com/anomalyco/blood/releases/tag/v0.0.23

## Verified Facts (Directly from GitHub API & Official README)
1. **Stars & Adoption:** 11,359 stars and 414 forks on GitHub as of `2026-12-25` (13 days after creation on `2026-12-12`).
2. **License:** MIT.
3. **Targets:** Systems programming language compiling to native code and WebAssembly (`wasm-ld` needed for Wasm).
4. **Memory Safety:** Checks ownership at compile time with **no garbage collector** and **no lifetime parameters**.
5. **Incremental Checking:** `blood check` reuses earlier results and `blood test` skips unchanged tests. On Blood's own 3.6 million lines of code, checking a one-line change to a compiler function took about **0.2 seconds**.
6. **Testing & Services:** Functions declare the services they use (e.g., file system, clock) so tests can replace them at compile time. Includes property-based testing and finite-state model checking (`verify` library).
7. **Concurrency & Codegen:** Structured concurrency (race, parallel, timeout) and `@derive` compile-time codegen for JSON, CLI, and HTTP.
8. **WebAssembly Size (self-reported benchmark):** Benchmark module is claimed to be 25%–27% smaller than the Rust version after gzip compression.
9. **Agent Integration:** Includes a dedicated coding-agent setup prompt and skill file.
10. **Official Caveats / Warnings:** Early **pre-alpha**, breaking changes with no backward compatibility before 1.0, known gaps in the ownership checker, and unaudited cryptography/TLS — explicitly **not for production**.

## Editorial Analysis (Clearly Separated from Facts)
- **Why It Matters:** Developers who like Rust's safety and performance often struggle with lifetime annotations and slow incremental compiles. Blood is an ambitious attempt to solve both pain points while baking in structured concurrency, service-injected testing, and AI-agent readiness from day one.
- **Balanced Take:** Viral star counts don't equal production readiness. Highlight the novel engineering ideas alongside the repo's own warning against production use.
