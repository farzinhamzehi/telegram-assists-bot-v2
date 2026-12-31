# CodeHub Topic Radar (`research/topic_radar.md`)

- **Eligible Ranked Stories:** 4
- **Filtered / Held Back (Low-Value, Stale, or Unverified):** 0
- **Duplicates Merged:** 0

## Ranked Editorial Candidates

### 1. Gleam v1.20.0 Bans ZeroVer, Verifies SemVer on Publish, and Adds gleam audit (Priority: 5.0/5.0)
- **Category:** Software Development & Programming | **Target Audience:** `Intermediate` | **Format:** Technical Explainer
- **Dates:** Published `2026-12-30` | Discovered `2026-12-31`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** Gleam v1.20.0 removes support for publishing v0.x.y (ZeroVer) packages, adds Elm-style automatic SemVer verification to gleam publish, introduces gleam audit backed by Erlang Ecosystem Foundation CNA advisories, enables edb BEAM breakpoint debugging, and stops querying the Hex API during builds.
- **Why It Matters:** Package ecosystems struggle with breaking changes hidden behind perpetual 0.x releases and unverified version bumps. Gleam enforces v1+ and checks public API diffs at publish time while adding built-in CVE auditing and zero-API-rate-limit dependency resolution.
- **Editorial Angle:** Why Gleam banned 0.x.y packages and built automatic SemVer API verification and CVE auditing directly into its language toolchain.
- **Sources:** https://gleam.run/news/banning-zerover-and-verifying-semver/, https://github.com/gleam-lang/gleam/releases/tag/v1.20.0, https://daily.dev/posts/banning-zerover-and-verifying-semver-gleam-v1-20-0-mvib8wmsm

### 2. Google Discloses Christmas Breach of Cloud Testing Environment Containing Gemini 4 Code (Priority: 4.45/5.0)
- **Category:** Technology Companies & Industry | **Target Audience:** `General technology audience` | **Format:** Breaking Tech News
- **Dates:** Published `2026-12-29` | Discovered `2026-12-31`
- **Scores:** Importance `4/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** Alphabet and Google disclosed that an attacker used a compromised employee credential on December 24–25, 2026 to access a standalone cloud testing environment and copy code linked to Gemini 4 Hydrogen and Gemini 4 Carbon, with no customer, training, or unreleased model data affected.
- **Why It Matters:** Highlights escalating targeted attacks against frontier AI labs' codebases and test environments, and the distinction between source code exfiltration and model weights.
- **Editorial Angle:** What happened in Google's Christmas testing-environment breach and why AI labs are facing targeted exfiltration campaigns.
- **Sources:** https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/, https://www.theguardian.com/technology/2026/dec/29/google-says-hackers-stole-code-linked-to-gemini-ai-models-over-christmas

### 3. Databricks Lakeflow Designer Adds SQL Expression Sorting and Live Genie One Artifacts (Priority: 3.9/5.0)
- **Category:** Software Development & Programming | **Target Audience:** `Intermediate` | **Format:** Tool & Release Spotlight
- **Dates:** Published `2026-12-29` | Discovered `2026-12-31`
- **Scores:** Importance `3/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** Databricks updated Lakeflow Designer on December 29, 2026 with SQL expression sorting in the Sort operator and live data enhancements for Genie One artifacts.
- **Why It Matters:** Incremental improvement for data engineering teams building visual ETL pipelines on Databricks.
- **Editorial Angle:** Year-end Lakeflow Designer updates for data engineers.
- **Sources:** https://docs.databricks.com/aws/en/release-notes/product/2026/december

### 4. Intel oneAPI DPC++/C++ & Fortran Compilers 2026.3.0 Release (Priority: 3.3/5.0)
- **Category:** Hardware & Computing | **Target Audience:** `Advanced` | **Format:** Tool & Release Spotlight
- **Dates:** Published `2026-12-23` | Discovered `2026-12-31`
- **Scores:** Importance `3/5`, Recency `3/5`, Credibility `Confirmed`
- **Summary:** Intel released version 2026.3.0 of its oneAPI toolkits and compilers (ifx and DPC++/C++), adding C23 vector math functions, OpenMP extensions, and Fortran 2023 deferred-length character variable enhancements.
- **Why It Matters:** Keeps Intel's HPC and heterogeneous CPU/GPU toolchain aligned with C23 and Fortran 2023 standards.
- **Editorial Angle:** Compiler updates in Intel oneAPI 2026.3.0 for C23 and Fortran 2023 workloads.
- **Sources:** https://www.intel.com/content/www/us/en/developer/tools/oneapi/toolkits.html
