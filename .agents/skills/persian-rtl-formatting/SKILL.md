---
name: persian-rtl-formatting
description: >-
  Use this skill after human-writing and before quality-review to enforce
  correct Persian RTL directionality, prevent English-first Persian sentences,
  safely isolate mixed Persian-English technical terms using Unicode BiDi
  isolates (LRI/PDI/FSI), and validate Telegram HTML output.
---

# Persian RTL & Bidirectional Formatting (`persian-rtl-formatting`)

Every Persian CodeHub post **must** pass through this skill after `human-writing` and **before** `quality-review` and `telegram-approval-publishing`.

---

## 1. Why Telegram Breaks Mixed Persian-English Posts (UAX #9)

Telegram computes paragraph base direction (`P2`/`P3` in the Unicode Bidirectional Algorithm) from the **first strong directional character** of each paragraph (`\n`-separated block):
- If a paragraph starts with `OpenAI ...`, `GPT-6.3 ...`, or `#OpenAI ...`, its first strong character is Latin (`L`), forcing the **entire paragraph into LTR**. Punctuation, parentheses, and word order visually flip.
- Neutral symbols (`( )`, `-`, `.`, `+`, `#`, `:`, `/`) next to English technical terms inside an RTL paragraph can attach to the wrong run unless properly structured or isolated.

---

## 2. Mandatory Writing Rules (Fix Direction at the Source)

1. **Never Start a Persian Paragraph or Sentence with English:**
   - Never: `OpenAI نسخه جدید مدل خود را منتشر کرد.`
   - Always: `شرکت OpenAI نسخه جدید مدل خود را منتشر کرد.`
   - Never: `GPT-6.3 قابلیت جدیدی دریافت کرده است.`
   - Always: `مدل GPT-6.3 قابلیت جدیدی دریافت کرده است.`
   - Never: `Full-Duplex امکان تعامل هم‌زمان را فراهم می‌کند.`
   - Always: `قابلیت Full-Duplex امکان تعامل هم‌زمان را فراهم می‌کند.`
2. **Keep Official Names & Technical Terms Unchanged:** Never translate `OpenAI`, `GPT-6.3`, `Full-Duplex`, `API`, `WebRTC`, or `CVE-2026-126187`. Introduce them naturally with a Persian noun (`شرکت`, `مدل`, `قابلیت`, `ابزار`, `پروژه`, `نسخه`, `آسیب‌پذیری`).
3. **Persian Punctuation in Persian Prose:** Use Persian comma `،`, question mark `؟`, and semicolon `؛` (not ASCII `,`, `?`, `;`) inside Persian sentences.
4. **Hashtag & Source Lines:**
   - Always place **Persian hashtags first** on the hashtag line (`#هوش_مصنوعی #خبر #OpenAI`, never `#OpenAI #هوش_مصنوعی`).
   - **NEVER use ZWNJ (`U+200C`) inside hashtags** — Telegram breaks hashtag parsing on `U+200C`. Use underscores (`#برنامه_نویسی`, `#سخت_افزار`, `#آسیب_پذیری`, `#متن_باز`, `#گیت_هاب`).
   - Always start source lines with a Persian label (`منابع: ...`, or `منبع: ...` for one link).
   - Use Persian `ی`/`ک`/`ه` (never Arabic `ي`/`ك`/`ة`), Persian thousands separator `٬` (never ASCII `,` inside Persian numbers), and no extra spaces before `،`/`؛`/`؟`/`!`.

---

## 3. Targeted Unicode BiDi Isolation (Minimal & Safe)

Only use Unicode directional isolates when UAX #9 would misorder punctuation or mixed spans:
- `LRI` (`U+2066`) ... `PDI` (`U+2069`) for LTR technical tokens with trailing/leading punctuation (`C++`, `C#`, `.NET`, `GPT-6.3`, `CVE-2026-126187`) or parenthetical English phrases `(Real-Time Computer-Use)` inside Persian prose.
- `FSI` (`U+2068`) ... `PDI` (`U+2069`) for auto-detected embedded spans when needed.
- **Strictly Forbidden:**
  - Never use override characters (`LRO`/`RLO`/`LRE`/`RLE`/`PDF`, `U+202A`–`U+202E`).
  - Never insert invisible BiDi characters inside URLs, `<a href="...">`, `#hashtags`, `<code>`, `<pre>`, or HTML tags.
  - Never spam invisible marks throughout the whole post.

---

## 4. Automated Validation & Normalization

Run the RTL validator on every draft:
```bash
python3 .agents/skills/persian-rtl-formatting/scripts/rtl_format_check.py drafts/<slug>/post.html
```

To safely apply minimal `LRI`/`PDI` isolation to ambiguous LTR-punctuation spans (without touching URLs, hashtags, or code):
```bash
python3 .agents/skills/persian-rtl-formatting/scripts/rtl_format_check.py --normalize drafts/<slug>/post.html
```

Fix every reported error (especially English-first sentences/paragraphs) in the Persian prose before handing off to `quality-review`.
