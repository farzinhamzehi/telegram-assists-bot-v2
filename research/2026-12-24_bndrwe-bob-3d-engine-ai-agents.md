# Research: Bndrwe/bob — 3D Modeling & Rendering Engine for AI Agents

- **Slug:** `2026-12-24_bndrwe-bob-3d-engine-ai-agents`
- **Domain:** Software Development
- **Primary Audience:** Intermediate
- **Credibility Status:** `Confirmed`
- **Event Date:** `2026-12-24` (Release `v1.3` published `2026-12-24T16:51:04Z`; repo created `2026-12-18T20:56:48Z`)
- **Publication Date:** `2026-12-24`

## Primary Sources
1. GitHub Repository: https://github.com/Bndrwe/bob
2. Latest Release (`v1.3`): https://github.com/Bndrwe/bob/releases/tag/v1.3

## Verified Facts (From Primary Sources)
- **License:** MIT License.
- **Adoption:** 3,806 GitHub stars within 6 days of creation (`2026-12-18` to `2026-12-24`).
- **Size & Dependencies:** Single static binary of **1,253,449 bytes (~1.25 MB)** with zero runtime dependencies (note: repo short description still cites 1.16 MB from an earlier build; README for v1.3 cites 1,253,449 bytes).
- **Target User:** Built specifically for AI coding agents (Claude Code, Codex, Cursor, etc.), not manual GUI editing.
- **Agent Ergonomics:**
  - Entire core language specification (`bob spec`) fits in ~1,000 tokens.
  - Every build returns structured geometry checks (closed solid/watertight, holes/genus, volume, bounding box, near-touching gaps) so agents can catch mistakes and self-correct.
  - Supports shell CLI and MCP (Model Context Protocol) server; batch runs of 20 variants through MCP cost ~70% fewer tokens per model than 20 separate calls.
- **Project-Reported Benchmark:** On Bob's 31-part benchmark set, builds up to 626× faster than Blender (265× average) and up to 2.8× faster than Sculta 0.5.0 (2.0× average). A plate with 160 sequential cuts builds in 0.055 seconds.
- **v1.3 Highlights (Dec 24, 2026):**
  - 2D sketches (`rect2d`, `fillet2d`, `cut2d`, `extrude2d`).
  - Smooth boolean blends (`smooth_add`, `smooth_cut`, `smooth_intersect`).
  - UV unwrapping (`unwrap()`) exported inside GLB.
  - Expanded formats: writes STEP, USDZ, USDA, PLY, OFF, AMF, DAE, X3D, VRML, plus GLB/STL/OBJ/3MF (and `bob-fbx` helper).
  - In-script geometric assertions: `assert clearance(a, b) >= 0.2`, `connected`, `grounded`, `swing_clear`, `slide_clear`.
  - Technical SVG drawings (`--draw part.svg`).
  - Built-in CPU path tracer with HDRI, physical skies, glass, metals, subsurface scattering, fur, weather effects, skeletons, and live preview.

## Analysis (Separated from Facts)
- **Why it matters:** Most software tools were designed for human mouse clicks inside heavy GUIs like Blender. Bob signals a broader shift toward *agent-native developer tools*: tiny, deterministic, headless binaries with ~1K-token specs and structured feedback loops designed explicitly for LLMs to inspect, assert, and self-correct.
- **Caveat / Framing:** Speedup numbers (626× vs Blender) come from the project's own 31-part benchmark set and should be clearly attributed as self-reported benchmarks.
