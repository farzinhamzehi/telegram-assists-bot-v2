# CodeHub Editorial & Brand Guidelines (`CHANNEL_GUIDELINES.md`)

> **Primary Source of Truth:** All content planned, researched, written, designed, reviewed, and published for **CodeHub** must comply with this document.

---

## 1. Brand Identity & Positioning

- **Channel Name:** CodeHub
- **Official Handle (Observed in History — Confirm with Owner):** `@codeeehub`
- **Official Brand Assets:** Official logo stored at `media/source/codehub-logo.jpg` (deep navy background, warm amber/gold skyline & circuit motif, slate-blue accents, bold white `CODE HUB` wordmark). Use this official asset when branding original cards/infographics; **never invent or alter the logo**.
- **Positioning:** A high-signal Persian **Technology & AI Intelligence Channel** that keeps developers and tech-savvy readers informed about the most important developments across AI, tech companies, software engineering, hardware, cybersecurity, emerging science, and the digital industry. Not a directory of random GitHub repos or generic tools.

---

## 2. Target Audience & Calibration Rule

CodeHub serves a broad technology and developer readership, **but every individual post MUST declare and target exactly one primary audience level**:

1. **`Beginner`:** Needs clear mental models, concrete context, and zero unexplained jargon.
2. **`Intermediate`:** Developers and practitioners comfortable with modern stacks, APIs, cloud, and everyday engineering workflows.
3. **`Advanced`:** Senior engineers, architects, and AI/security specialists who want technical depth, benchmarks (when sourced), and tradeoffs without introductory fluff.
4. **`General technology audience`:** Tech-curious readers following AI, big tech companies, hardware, science, and digital industry shifts without requiring coding prerequisites.

**Golden Rule:** Never force every post to target all audience levels. Calibrate depth, vocabulary, and context strictly to the declared primary audience.

---

## 3. Content Strategy (Technology & AI Intelligence Domains)

See [`EDITORIAL_MIX.md`](EDITORIAL_MIX.md) for target quotas and filters. CodeHub actively monitors and covers:
1. Artificial Intelligence (models, agents, research, multimodal, infrastructure)
2. Technology Companies (launches, strategy, acquisitions, competition)
3. Software Development & Programming (major language/framework/ecosystem shifts)
4. Hardware & Computing (chips, GPUs, data centers, consumer hardware, robotics)
5. Cybersecurity & Privacy (critical vulnerabilities, breaches, patches, research)
6. Science & Emerging Technologies (quantum, space, biotech+AI, spatial computing)
7. Internet & Digital Industry (platforms, browsers, search, cloud, infrastructure)

Open-source projects and developer tools are covered **only** when they carry genuine news value, a notable technical breakthrough, or significant practical impact.

---

## 4. Writing Style & Persian Language Rules

### Voice & Tone
- Sound like an experienced, helpful developer talking to peers in Persian (**محاوره‌ایِ فنی و طبیعی**).
- Be direct, scannable, and substance-first.

### Strictly Avoid
- Generic AI openings and conclusions (`در دنیای امروز...`, `در این مقاله قصد داریم...`, `بیایید نگاهی بیندازیم...`, `نکته قابل توجه این است که...`, `در نهایت می‌توان گفت...`, `امیدوارم این مطلب برای شما مفید باشد.`).
- Repetitive AI scaffolding (especially forcing every post into `Title + 4 identical ✅ Bold-Label bullets`). Prefer natural Persian paragraphs and vary structure by content type.
- Excessively stiff/bookish Persian (`به ارمغان می‌آورد`, `مورد بهره‌برداری قرار می‌گیرد`).
- Artificial enthusiasm, clickbait, or unsupported superlatives (`بهترین ابزار تاریخ`, `انقلابی‌ترین`, `صددرصد تضمینی`).
- Fake personal anecdotes or pretending to have tested something without evidence.
- Unnecessary full English sentences inside Persian prose (use inline English technical terms naturally, not whole English paragraphs unless quoting).

> **Mandatory Workflow Pass:** Every written draft, caption, tutorial, or video script must pass through the `human-writing` skill before `quality-review`.

### Persian Orthography & Technical Terms
- **ZWNJ (`نیم‌فاصله`):** Always use proper half-space (`می‌شه`, `می‌تونید`, `برنامه‌نویسی`, `متن‌باز`, `ابزارها`).
- **Standard English Terms:** Keep established technical terms in English (`API`, `WebRTC`, `Risk Score`, `Clean Code`, `SSR`, `MIT License`, `GitHub`) rather than awkward translations.
- **Spelling Accuracy:** Verify technical names (`Fork Bomb`, not `Folk Bomb`; `shadcn/ui`, not `Shadc/UI`).

### Persian RTL & Bidirectional Formatting (Telegram UAX #9)
- **Never Start a Persian Paragraph or Sentence with an English Word:** Telegram derives paragraph direction from the first strong BiDi character. Starting with `OpenAI...`, `GPT-6.3...`, or `Full-Duplex...` forces the entire paragraph into LTR and scrambles reading order. Always introduce English names naturally in Persian first (`شرکت OpenAI...`, `مدل GPT-6.3...`, `قابلیت Full-Duplex...`).
- **Keep Official Names Unchanged:** Never translate product/company/technical names.
- **Hashtag & Source Lines:** Always put Persian hashtags first (`#هوش_مصنوعی #خبر #OpenAI`) and start source lines with a Persian label (`منابع: ...`).
- **Safe BiDi Isolation:** Use `LRI` (`U+2066`)...`PDI` (`U+2069`) or `FSI` (`U+2068`)...`PDI` (`U+2069`) *only* where needed for ambiguous LTR-with-punctuation tokens (`C++`, `GPT-6.3`, `CVE-2026-126187`). Never insert invisible BiDi marks inside URLs, hashtags, `<code>`, or `<pre>`, and never use BiDi override characters (`U+202A`–`U+202E`).
- Every post must pass `persian-rtl-formatting` (`rtl_format_check.py`) before `quality-review`.

### Emoji & Hashtag Rules
- **Emojis:** Purposeful visual anchors only (1 hook emoji + optional 3–5 bullet markers like `✅`, `🔹`, `🚨`, `👉`). Never spam emojis mid-sentence.
- **Hashtags:** Use **3 to 5** canonical hashtags at the end of the post (or omit for pure memes if appropriate), **Persian hashtags first**. **CRITICAL Telegram Rule — NEVER put ZWNJ (`U+200C` / `نیم‌فاصله`) inside hashtags!** Telegram splits hashtag entities on `U+200C` (e.g., `#برنامه‌نویسی` breaks into `#برنامه`). Always use underscores (`_`) instead of ZWNJ inside hashtags:
  - Canonical tags: `#هوش_مصنوعی`, `#امنیت_سایبری` / `#امنیت`, `#گیت_هاب`, `#اوپن_سورس`, `#متن_باز`, `#برنامه_نویسی`, `#سخت_افزار`, `#آسیب_پذیری`, `#توسعه_نرم_افزار`, `#مهندسی_نرم_افزار`, `#شرکت_های_فناوری`, `#قانون_گذاری`, `#نیمه_رسانا`, `#روز_صفر`, `#جاوااسکریپت`, `#فرانت_اند`, `#بک_اند`, `#ابزار`, `#فکت`, `#فان`, `#آموزش`, `#خبر`.
- **Canonical `meta.json` Schema (Required Keys):**
  - `slug` (`YYYY-MM-DD_<short-slug>`), `title`, `category` (exact one of the 7 domains in `EDITORIAL_MIX.md`), `audience` (`Beginner` | `Intermediate` | `Advanced` | `General technology audience`), `credibility_status` (`Confirmed` | `Reported`), `template`, `event_date` (`YYYY-MM-DD`), `publication_date` (`YYYY-MM-DD`), `research_notes` (`research/<slug>.md`), `sources` (direct canonical article/advisory/repo URLs — never shorteners or generic news homepages), `parse_mode` (`"HTML"`), `intended_action` (`"sendPhoto"` | `"sendVideo"` | `"sendMessage"` | `"sendMediaGroup"`), `media_paths` (repo-relative `media/generated/...` or `media/source/...`, PNG/JPG only for `sendPhoto`), `created_at` (ISO-8601 UTC).

---

## 5. Post Formatting & Telegram Limits

- **CodeHub Editorial Length Policy (Autonomous Mode):** Target **350–650 rendered characters**, hard cap **`<= 750` chars** (`<= 900` chars only when containing a `<pre>` code block).
- **Telegram Bot API Hard Limits:** Photo / video caption **`<= 1,024` UTF-16 code units** (text-only `<= 4,096`). Both Unicode codepoints and UTF-16 units are enforced automatically.
- **Formatting:** Use Telegram HTML (`<b>`, `<i>`, `<code>`, `<pre>`, `<a href="...">`, `<blockquote>`, `<tg-spoiler>`) cleanly. Escape literal `<`, `>`, and `&` (`&amp;` inside `href` query strings). Avoid broken Markdown escapes.
- **Links:** Always use direct canonical URLs (`https://github.com/...`, `https://docs...`). **Never use opaque URL shorteners** (`b2n.ir`, `bit.ly`, etc.). Always disable Telegram link preview cards (`link_preview_options: {"is_disabled": true}`) on `sendMessage` so external website preview images do not clutter posts.
- **Footer Signature:** Use `🔴 <a href="https://t.me/codeeehub">&lt;CodeHub/&gt;</a>` consistently (which renders in Telegram as `🔴 <CodeHub/>` linked to `@codeeehub`). Note: in Telegram HTML, `<` and `>` inside `<CodeHub/>` **must** be escaped as `&lt;CodeHub/&gt;`.

---

## 6. Visual & Video Guidelines

### Media Selection Matrix
| Post Type | Preferred Media |
| :--- | :--- |
| Tool / Website intro | Real product screenshot or clean framed UI capture |
| GitHub repository | Actual repo preview / README hero / terminal output |
| Conceptual / Tutorial | Clean diagram, code graphic, or mobile-first infographic |
| News / Release | Official announcement visual or clean editorial card |
| Fact / Quote | Minimalist educational card |
| Meme / Culture | Appropriate relatable illustration |
| Text-only micro-tip | No image needed if visual adds zero value |

### Image Standards
- **Mobile-First Readability:** High contrast, large legible typography, `1:1` (`1080x1080` / `1200x1200`), `4:5` (`1080x1350`), or `16:9` (`1280x720`).
- **No Fabricated UI Screenshots:** Never use AI image generation to fake a real product's interface.
- **Persian Text in Generated Images:** Because AI image generators often distort Persian/RTL glyphs, keep generated illustrations text-free or use short English technical labels (e.g., `ipok.io`), or render Persian infographics deterministically via HTML/CSS.

### Video Standards
- Produce a clear concept, Persian script, scene-by-scene storyboard, on-screen captions, and editing notes.
- Because automated video rendering (`ffmpeg` / video-gen) is not configured in this workspace, **never claim a video file was rendered** unless an actual verified `.mp4` exists.

---

## 7. Research, Fact-Checking & Attribution

- **Accuracy Over Speed:** Never publish unverified rumors as confirmed facts.
- **Source Priority:** (1) Official company announcements/blogs & release notes, (2) Official docs/repos/research papers, (3) Reputable tech publications & engineering blogs, (4) Trusted journalists/analysts, (5) Community discussions (for discovery only—verify claims via primary sources before writing).
- **Mandatory Verification Checks:**
  - Verify **original publication date** and distinguish it from the **event date**.
  - Tag every story's credibility status: `Confirmed`, `Reported`, `Rumored`, or `Speculative`.
  - Cross-check major claims across at least two reliable sources when possible.
  - Clearly separate confirmed facts from editorial analysis.
- **Never Invent:** Benchmarks, statistics, quotes, capabilities, release dates, pricing, or company statements.
- **Copyright & Attribution:** Link primary sources directly for readers. Never repost third-party visuals without attribution.
- **Safety:** Never publish exploit payloads, malware lures, or AI jailbreak prompts. Security posts must focus on awareness, impact, and remediation.
