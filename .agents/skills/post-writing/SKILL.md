---
name: post-writing
description: >-
  Use this skill to draft or edit Persian Telegram posts for CodeHub using
  CHANNEL_GUIDELINES.md and the appropriate template in templates/, ensuring
  audience calibration, natural developer Persian, and Telegram length limits.
---

# Post Writing

## Steps
1. **Load Context:** Read [CHANNEL_GUIDELINES.md](../../../CHANNEL_GUIDELINES.md), `research/<slug>.md`, and the matching template in `templates/`.
2. **Calibrate to Audience:** Confirm the single primary audience (`Beginner`, `Intermediate`, `Advanced`, or `General technology audience`) and adjust depth and terminology accordingly.
3. **Draft in Persian (Telegram HTML):**
   - Lead with the actual development and **why it matters** (technical and business context), never a generic AI intro or ad-copy hook.
   - Include important technical details without overwhelming the declared audience.
   - Separate confirmed facts from editorial analysis, and link primary sources directly.
   - Format cleanly with Telegram HTML (`<b>`, `<i>`, `<code>`, `<pre>`, `<a href="...">`, `<blockquote>`), 3–5 normalized hashtags, and the channel signature (`🔴 <a href="https://t.me/codeeehub">&lt;CodeHub/&gt;</a>`).
4. **Enforce Length Limits:**
   - Media post (photo/video): **<= 1,024 rendered characters** (target 500–900).
   - Text-only post: **<= 4,096 rendered characters** (target 400–1,400).
5. **Save Draft Package:** Write `drafts/<slug>/post.html` and `drafts/<slug>/meta.json` (title, slug, pillar, template, audience, parse_mode="HTML", intended_action, media_paths, sources).
6. **Mandatory Handoff to `human-writing`:** Before sending any draft to `quality-review`, run the `human-writing` skill on `drafts/<slug>/post.html` to remove AI patterns, improve sentence rhythm and paragraph flow, and ensure natural CodeHub Persian without altering technical facts.
