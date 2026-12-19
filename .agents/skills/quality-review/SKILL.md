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
4. **Links & Formatting:** Verify all URLs are direct (no shorteners), HTML tags are balanced (`<b>`, `<i>`, `<code>`, `<pre>`, `<a href="...">`, `<blockquote>`), and footer signature (`🔴 <a href="https://t.me/codeeehub">&lt;CodeHub/&gt;</a>`) + 3–5 canonical hashtags are present.
5. **Telegram Length Limits:** Strip HTML tags to verify rendered length is **<= 1,024 chars** for photo/video posts and **<= 4,096 chars** for text-only posts.
6. **Visual & Copyright Check:** Inspect attached images via `read_file` for mobile legibility, zero garbled text, no fabricated UI screenshots, and proper attribution.

## Output
Write `drafts/<slug>/review.md` with status `PASS` or `FAIL` and list any required fixes. Fix all `FAIL` items before calling `telegram-approval-publishing`.
