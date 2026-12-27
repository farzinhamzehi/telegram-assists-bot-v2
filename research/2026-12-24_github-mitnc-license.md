# Research Notes: `the-shop/mitnc` (`MITNC-1.0`)

- **Slug:** `2026-12-24_github-mitnc-license`
- **Category / Domain:** Internet & Digital Industry (Open-Source Licensing & Developer AI Culture)
- **Primary Audience:** `Intermediate`
- **Discovery Date:** `2026-12-24`
- **Event / Original Publication Dates:**
  - Anthropic safeguard announcement: `2026-12-18`
  - `the-shop/mitnc` repository created: `2026-12-19T13:24:49Z`
  - Latest push observed: `2026-12-23T15:41:27Z`
- **Credibility Status:** `Confirmed`

## Verified Primary Sources
1. GitHub repository (`the-shop/mitnc`): `https://github.com/the-shop/mitnc` — HTTP 200; live GitHub API confirmed `23,880` stars on `2026-12-24`.
2. Anthropic official announcement (*Expanding our safeguards on AI research*): `https://www.anthropic.com/news/expanding-safeguards-ai-research` — HTTP 200 (published `2026-12-18`).

## Verified Facts (Strictly Separated from Analysis)
- On `2026-12-18`, Anthropic announced that starting with its next Opus model, it will block public users from conducting LLM pretraining research (data, tokenizers, architectures, optimizers, scaling) and cap released models' AI R&D capabilities, while keeping its own internal research models uncapped.
- On `2026-12-19`, web development agency The Shop published `the-shop/mitnc` introducing **MITNC-1.0** ("MIT + NO CLAUDE License").
- As of `2026-12-24`, the repository has reached **23,880 stars** on GitHub.
- `MITNC-1.0` grants MIT-style permissive rights (copy, modify, distribute, sublicense, sell) to everyone **except Anthropic, PBC**, its affiliates, personnel/contractors acting on its behalf, crawlers, training/post-training/RL/distillation/evaluation pipelines, products, and internal research models.
- The license also explicitly reserves text-and-data-mining (TDM) rights under EU DSM Directive Article 4(3).
- The project states its custom SPDX identifier is `LicenseRef-MITNC-1.0` and acknowledges it is **not** an OSI/FSF-approved open-source license (due to named-entity restriction).

## Editorial Analysis (Why It Matters)
- `MITNC-1.0` captures a sharp flashpoint in late-2026 developer culture: frustration over AI labs drawing freely from public open-source work while restricting independent researchers' access to frontier model capabilities.
- For maintainers, the practical nuance matters: because it excludes a specific entity, `MITNC-1.0` is legally a **source-available** license rather than true open source (OSI/FSF), which affects compatibility with strict open-source ecosystems and package registries.
