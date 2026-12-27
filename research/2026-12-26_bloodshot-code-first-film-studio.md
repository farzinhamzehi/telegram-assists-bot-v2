# Research Notes: Anomaly Bloodshot — Code-First 3D Film Studio

- **Slug:** `2026-12-26_bloodshot-code-first-film-studio`
- **Domain:** Software Engineering & Open Source / Developer AI Culture
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed` (official GitHub repository & README inspected live)
- **Repository Created:** `2026-12-25T22:13:37Z`
- **Latest Push:** `2026-12-26T20:33:44Z`
- **Stars at Check Time:** `2,638`
- **License:** `MIT`
- **Version:** `0.1.0` (targeting Blood `0.0.23`)

## Verified Primary Source
- GitHub repository: https://github.com/anomalyco/bloodshot

## Confirmed Facts
- Built by **Anomaly** (`anomalyco`), written entirely in the **Blood** systems programming language.
- Combines 3D modeling, path tracing, simulation/FX, 2D motion graphics, compositing, editing, and sound mastering in a single codebase.
- Each film compiles to a single **~5 MB native binary** with **no third-party runtime libraries**.
- **Deterministic frame rendering:** Every frame renders independently with identical pixels and audio, allowing distributed rendering across machines in any order.
- Hardware support: MetalRT path tracing on Apple Silicon, plus headless Linux CPU/WGSL rendering.
- Supports H.264, HEVC, ProRes, and EXR export, plus BS.1770-4 loudness mastering.
- Built for fast iteration and AI agents: can check frames on CPU in milliseconds for clipping, overlaps, and pops before full rendering.
- Explicitly marked early alpha (`0.1.0`) with breaking changes expected before `1.0`.

## Editorial Analysis
- **Why it matters:** Film and motion-graphics pipelines usually glue together five separate GUI apps with fragile assets and opaque project files. Compiling an entire deterministic film pipeline into a ~5 MB binary turns video production into version-controlled, reproducible software engineering that both developers and AI agents can iterate on programmatically.
