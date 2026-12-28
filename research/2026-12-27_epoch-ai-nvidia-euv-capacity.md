# Research Notes: Nvidia AI Chips & Global EUV Lithography Capacity Share (Epoch AI)

- **Slug:** `2026-12-27_epoch-ai-nvidia-euv-capacity`
- **Title:** Nvidia's AI chips use 6–9% of world EUV capacity, up from 1% in 2023
- **Category:** `Technology Companies & Industry`
- **Primary Audience:** `Advanced` (calibration: semiconductor manufacturing, lithography exposures, HBM vs logic breakdown, Monte Carlo uncertainty, yield sensitivity)
- **Credibility Status:** `Confirmed` (primary analytical publication by Epoch AI, Creative Commons BY license)
- **Template Suggestion:** `Industry Analysis` / `Breaking Tech News` (`templates/industry-analysis.md` or `templates/tech-news.md`)
- **Discovery Date:** `2026-12-27`
- **Original Publication Date:** `2026-12-22` (Epoch AI Data Insight by Luukas Heydemann)
- **Event / Data Reference Date:** `2023 Q1` – `2026 Q4` (historical + part estimate/forecast) and `2027 Q1–Q2` (forecast)

## Canonical Source Links
- **Primary Source:** `https://epoch.ai/data-insights/nvidia-euv-capacity-share` (HTTP 200 verified)
- **Secondary Cross-Check 1:** `https://explainx.ai/blog/nvidia-ai-chips-6-9-percent-world-euv-capacity-epoch-ai-december-2026` (HTTP 200 verified)
- **Secondary Cross-Check 2:** `https://tldr.tech/story/a2f3b972-fc3e-4c13-a54b-a4b2f648b0db` (HTTP 200 verified)

## Verified Facts (Strictly Separated from Analysis)

| Claim | Value / Detail | Primary Source | Cross-Check |
| :--- | :--- | :--- | :--- |
| Publication date & author | December 22, 2026; Luukas Heydemann (Epoch AI); CC-BY license | `https://epoch.ai/data-insights/nvidia-euv-capacity-share` | `https://explainx.ai/blog/nvidia-ai-chips-6-9-percent-world-euv-capacity-epoch-ai-december-2026` |
| EUV sole supplier | ASML (Netherlands) is the sole manufacturer of EUV lithography machines | `https://epoch.ai/data-insights/nvidia-euv-capacity-share` | `https://explainx.ai/blog/nvidia-ai-chips-6-9-percent-world-euv-capacity-epoch-ai-december-2026` |
| Definition of 1 EUV exposure | One silicon wafer passing through an EUV scanner once to print one circuit layer (includes defective dies & repeated exposures) | `https://epoch.ai/data-insights/nvidia-euv-capacity-share` | — |
| Share of global EUV capacity (2023) | `0.6–1.2%` (~1%) | `https://epoch.ai/data-insights/nvidia-euv-capacity-share` | `https://tldr.tech/story/a2f3b972-fc3e-4c13-a54b-a4b2f648b0db` |
| Share of global EUV capacity (2025) | `4.1–6.6%` | `https://epoch.ai/data-insights/nvidia-euv-capacity-share` | `https://tldr.tech/story/a2f3b972-fc3e-4c13-a54b-a4b2f648b0db` |
| Share of global EUV capacity (2026 est.) | `5.8–8.9%` (headline rounded: **6–9%**) | `https://epoch.ai/data-insights/nvidia-euv-capacity-share` | `https://explainx.ai/blog/nvidia-ai-chips-6-9-percent-world-euv-capacity-epoch-ai-december-2026` |
| Projected share (H1 2027) | `6.3–11.0%` (`2027 Q1`: 6.09–10.44%, mean 7.98%; `2027 Q2`: 6.40–11.60%, mean 8.66%) | `https://epoch.ai/data-insights/nvidia-euv-capacity-share` | `https://tldr.tech/story/a2f3b972-fc3e-4c13-a54b-a4b2f648b0db` |
| Total annual exposures (Nvidia AI chips) | `0.73M` (2023, range `0.53–0.96M`) → `7.4M` (2025, `6.0–8.9M`) → `12.6M` (2026 est., `10.8–14.7M`) | `https://epoch.ai/data-insights/nvidia-euv-capacity-share` | — |
| Growth rate vs global EUV supply | Nvidia exposures: `4.6×` (2024), `2.2×` (2025), `+72%` / `1.7×` (2026 est., 90% CI `53–95%`). Global EUV capacity: `+24–25%` / `1.25×` in 2026 (`+20%` scanners, `+4%` exposures/scanner) | `https://epoch.ai/data-insights/nvidia-euv-capacity-share` | `https://explainx.ai/blog/nvidia-ai-chips-6-9-percent-world-euv-capacity-epoch-ai-december-2026` |
| Memory (HBM) share of Nvidia EUV exposures | `~2%` (2023) → `55%` (2025) → **`58%` (2026 est.)**, sensitivity range `44–66%` | `https://epoch.ai/data-insights/nvidia-euv-capacity-share` | `https://explainx.ai/blog/nvidia-ai-chips-6-9-percent-world-euv-capacity-epoch-ai-december-2026` |
| Per-chip EUV exposures | `A100`: `0`; `H100`: `0.33` → `0.31` (after yield improvement); `H200`: `0.67`; `B200`: `1.41` → `1.20`; `B300`: `1.56` → `1.51`; `Rubin`: `2.64` | `https://epoch.ai/data-insights/nvidia-euv-capacity-share` | — |
| HBM supplier divergence (B300) | With **Micron HBM** (DUV-only): `0.63` EUV exposures; with **Samsung HBM** (EUV layers): `2.21` EUV exposures | `https://epoch.ai/data-insights/nvidia-euv-capacity-share` | — |
| HBM memory capacity per chip | Increased from `80 GB` (H100/HBM3) to `288 GB` (HBM3E/HBM4 using 4–7 EUV layers at SK hynix/Samsung) | `https://epoch.ai/data-insights/nvidia-euv-capacity-share` | — |
| Manufacturers using EUV for Nvidia | Only **TSMC**, **SK hynix**, and **Samsung** | `https://epoch.ai/data-insights/nvidia-euv-capacity-share` | — |

## Analysis — Separated from Facts (Why It Matters)
- The binding physical bottleneck for scaling AI accelerators is no longer just GPU wafer area or TSMC CoWoS packaging—**over half (58%) of Nvidia's EUV footprint now comes from High-Bandwidth Memory (HBM)**.
- Because Nvidia's EUV demand is compounding at roughly `1.7×` per year while ASML's global installed EUV throughput is expanding at only `1.25×` per year, Nvidia's share of *addressable* EUV capacity (specifically at TSMC, SK hynix, and Samsung—not all global fabs) is already materially higher than the `6–9%` global figure.
- Supplier choice creates a massive hidden architectural lever: pairing B300 with Micron's DUV-patterned HBM drops EUV exposure demand by more than `3×` compared to Samsung's EUV-patterned HBM (`0.63` vs `2.21`). That explains why hyperscalers and memory makers face intense supply-chain trade-offs heading into the Rubin generation (`2.64` exposures per chip).

## Caveats, Assumptions & Methodological Limitations
- **Unpublished yields:** No foundry or memory vendor publishes exact wafer yields; Epoch AI models logic yields at `44–93%` (accounting for binned/partially defective dies) and HBM yields at `50–80%` across `20,000` Monte Carlo draws.
- **Exposure-to-sale lag:** The model shifts chip sales two quarters earlier to approximate fab exposure timing; therefore, `2026 Q2` is a partial estimate and `2026 Q3` onward relies on sales forecasts (including Nvidia FY2028 guidance converted to CY2027).
- **EUV ≠ total lithography:** DUV layers (especially Micron's HBM and older A100 nodes) are excluded, so this measures *EUV* capacity specifically, not total wafer fab equipment.
- **Addressable vs global denominator:** Denominator includes all EUV scanners worldwide (including Intel and other non-Nvidia suppliers), so Nvidia's share among TSMC/SK hynix/Samsung is higher than reported.
