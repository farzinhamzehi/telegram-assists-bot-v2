---
name: visual-production
description: >-
  Use this skill to decide whether a CodeHub post needs an image, select the
  right visual approach (real screenshot, generated illustration, or clean
  infographic), produce or collect the asset, and verify mobile readability.
---

# Visual Production

## Decision Rule (Mandatory in Autonomous Mode)
`config/autonomous_config.json` sets `require_media: true`: every autonomous post MUST attach one high-contrast, verified PNG/JPG asset stored under `media/generated/` or `media/source/` (never inside `drafts/.../media/`, and convert `.webp` to `.png`/`.jpg` for reliable Telegram `sendPhoto` rendering):
- **Tool / Website / GitHub Repo:** Prefer a **real screenshot** or terminal capture saved in `media/source/`. Never use AI image generation to fake a real UI.
- **Concept / News / Fact / Security / Analysis:** Use an original 16:9 dark-mode illustration (`image-generator` subagent) or clean diagram saved in `media/generated/<slug>.jpg` (or `.png`).

## Visual Standards
- **Aspect Ratios:** `16:9` (`1280x720` / `1344x756`) default; `1:1` or `4:5` also acceptable. Format: **JPG or PNG** (no `.webp` for `sendPhoto`).
- **Persian Text Warning:** AI image generators frequently distort Persian/RTL glyphs. Keep generated art text-free or use short English technical labels (e.g., `ipok.io`), or render Persian infographics deterministically via HTML/CSS.
- **Brand Assets:** Official CodeHub logo is at `media/source/codehub-logo.jpg` (deep navy, amber/gold, slate-blue, white). Use it cleanly when branding original graphics and never invent an alternate logo.
- **Mandatory Visual Inspection:** Always inspect every produced or collected image via `read_file` before passing it to `quality-review` to verify high contrast, mobile legibility, and zero garbled text. Any Persian copy inside infographics or companion captions must also pass through `human-writing` before `quality-review`.
