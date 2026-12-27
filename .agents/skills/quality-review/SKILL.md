---
name: quality-review
description: >-
  Use this skill before presenting any CodeHub draft for human approval to
  audit technical accuracy, Persian grammar and tone, source links, Telegram
  length limits, visual quality, copyright attribution, and brand consistency.
---

# Quality Review

## Audit Checklist
1. **Audience & Credibility Alignment:** Confirm depth matches `meta.json`'s `audience` (`Beginner` | `Intermediate` | `Advanced` | `General technology audience`), verify the story is still current, and reject any `Rumored`/`Speculative` item written as confirmed fact.
2. **Technical & News Fact-Check:** Compare every claim, date (publication date vs event date), version, quote, and statistic in `post.html` against `research/<slug>.md`. Confirm facts are clearly separated from analysis.
3. **Human-Writing, RTL & Persian Audit:** Run both:
   - `python3 .agents/skills/human-writing/scripts/lint_human_writing.py drafts/<slug>/post.html`
   - `python3 .agents/skills/persian-rtl-formatting/scripts/rtl_format_check.py drafts/<slug>/post.html`
   Confirm both pass. Reject any draft with English-first Persian paragraphs/sentences, broken BiDi isolates, banned AI clichés, repetitive symmetrical `✅ <b>Label:</b>` AI bullet templates, unnecessary padding, forced slang, or fabricated personal experiences. Check ZWNJ (`نیم‌فاصله`) and accurate English technical spelling.
4. **Preflight, Links, Hashtags & Formatting:** Run `python3 .agents/skills/telegram-approval-publishing/scripts/publish_telegram.py --preflight drafts/<slug>` (non-mutating). Verify all URLs are direct article/advisory/repo links (no shorteners, tracking params, or generic news homepages), HTML tags are balanced with no unescaped `<`/`>`/`&`, footer signature (`🔴 <a href="https://t.me/codeeehub">&lt;CodeHub/&gt;</a>`) is exact, and 3–5 Persian-first **underscore** hashtags (zero ZWNJ `U+200C` inside `#hashtags`) are present.
5. **Telegram & Editorial Length Limits:** Verify rendered length is **`<= 750` chars** (`<= 900` only with `<pre>`) and **`<= 1,024` UTF-16 code units** for media captions; confirm `media_paths` is non-empty (`require_media: true`), stored under `media/`, and PNG/JPG (not `.webp`).
6. **Visual & Copyright Check:** Inspect attached images via `read_file` for mobile legibility, zero garbled text, no fabricated UI screenshots, and proper attribution.

## Output
Write `drafts/<slug>/review.md` with status `PASS` or `FAIL` and list any required fixes. Fix all `FAIL` items before calling `telegram-approval-publishing`.
