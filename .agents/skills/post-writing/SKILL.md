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
4. **Enforce Length Limits & Telegram-Safe Hashtags:**
   - Editorial cap: target **350–650 rendered chars**, hard cap **`<= 750`** (**`<= 900`** only with a `<pre>` code block). Telegram API hard cap: `<= 1,024` UTF-16 code units for media captions.
   - **Hashtags:** 3–5 Persian-first hashtags using **underscores (`_`), NEVER ZWNJ (`U+200C`)** (Telegram breaks `#برنامه‌نویسی` into `#برنامه`; write `#برنامه_نویسی`, `#سخت_افزار`, `#آسیب_پذیری`, `#متن_باز`, `#گیت_هاب`).
   - **Sources:** Start line with `منابع:` (or `منبع:` for 1 link) using direct canonical article/advisory/repo URLs (never shorteners or generic news homepages).
5. **Save Draft Package (Canonical Schema):** Write `drafts/<slug>/post.html` and `drafts/<slug>/meta.json` with exact canonical keys: `slug`, `title`, `category` (one of the 7 domains in `EDITORIAL_MIX.md`), `audience`, `credibility_status` (`Confirmed` | `Reported`), `template`, `event_date`, `publication_date`, `research_notes` (`research/<slug>.md`), `sources`, `parse_mode: "HTML"`, `intended_action: "sendPhoto"`, `media_paths`, `created_at`.
6. **Mandatory Handoff to `human-writing`:** Before sending any draft to `quality-review`, run the `human-writing` skill on `drafts/<slug>/post.html` to remove AI patterns, improve sentence rhythm and paragraph flow, and ensure natural CodeHub Persian without altering technical facts.
