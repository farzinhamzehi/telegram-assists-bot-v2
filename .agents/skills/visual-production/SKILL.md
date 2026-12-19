---
name: visual-production
description: >-
  Use this skill to decide whether a CodeHub post needs an image, select the
  right visual approach (real screenshot, generated illustration, or clean
  infographic), produce or collect the asset, and verify mobile readability.
---

# Visual Production

## Decision Rule
Do not generate an image for every post—only when it materially improves clarity or stopping power:
- **Tool / Website / GitHub Repo:** Prefer a **real screenshot** or terminal capture saved in `media/source/`. Never use AI image generation to fake a real UI.
- **Concept / News / Fact / Security:** Use an original illustration (`image-generator` subagent) or a clean diagram/infographic saved in `media/generated/`.
- **Micro-tip / Urgent Text Alert:** Text-only is often stronger.

## Visual Standards
- **Aspect Ratios:** `1:1` (`1080x1080` / `1200x1200`), `4:5` (`1080x1350`), or `16:9` (`1280x720`).
- **Persian Text Warning:** AI image generators frequently distort Persian/RTL glyphs. Keep generated art text-free or use short English technical labels (e.g., `ipok.io`), or render Persian infographics deterministically via HTML/CSS.
- **Brand Assets:** Official CodeHub logo is at `media/source/codehub-logo.jpg` (deep navy, amber/gold, slate-blue, white). Use it cleanly when branding original graphics and never invent an alternate logo.
- **Mandatory Visual Inspection:** Always inspect every produced or collected image via `read_file` before passing it to `quality-review` to verify high contrast, mobile legibility, and zero garbled text. Any Persian copy inside infographics or companion captions must also pass through `human-writing` before `quality-review`.
