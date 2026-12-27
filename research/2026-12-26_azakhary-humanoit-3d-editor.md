# Research Notes: `azakhary/humanoit` Open-Source 3D Character Editor

- **Slug:** `2026-12-26_azakhary-humanoit-3d-editor`
- **Category:** Software Development
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`
- **Discovery Date:** `2026-12-26`
- **Repository Created Date:** `2026-12-15`
- **Last Pushed Date:** `2026-12-24`
- **Primary Sources:**
  - https://github.com/azakhary/humanoit
  - https://humanoit.dev/
  - https://github.com/azakhary/humanoit/blob/main/docs/browser-and-mcp.md

## Verified Facts
- Built and maintained by solo developer Avetis Zakharyan (`azakhary`).
- Reached **7,848 stars** and **1,145 forks** on GitHub within 11 days of creation (verified via GitHub API on 2026-12-26).
- Written in **JavaScript** using **Three.js**; local preview runs in desktop Chrome/Edge with Node.js 22.12+.
- Original code, docs, and three Soft Porcelain v1 texture maps are licensed under **MIT** (third-party assets carry separate licenses in `LICENSES.md`).
- Unifies three 3D character workflows in a single browser tab:
  1. Body and face sculpting (MetaHuman Creator-style controls).
  2. Strand-based hair grooming and tinting (Ornatrix-style tools).
  3. 2D pattern-based garment design and draping (Marvelous Designer-style workflow; native cloth simulation requires the optional Companion app).
- Exports editable `.humanoit` projects, rigged GLB models, neutral animation rigs, OBJ geometry, CSV measurements, and PNG viewport renders.
- Includes a local **MCP server** bundled in the shared macOS/Windows Companion app, letting local AI assistants fit characters, design hair, and create garments inside an active project with user permission.

## Analysis (Why It Matters)
- Historically, character pipelines forced artists and game developers to jump between three separate proprietary desktop apps. Bringing them into one MIT-licensed browser tab with a local MCP bridge marks a notable shift toward agent-ready, web-native 3D tooling.
