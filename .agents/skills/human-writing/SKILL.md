---
name: human-writing
description: >-
  Use this skill to transform AI-generated Persian drafts, captions,
  tutorials, descriptions, and video scripts into natural, authentic,
  human-sounding CodeHub content before quality-review.
---

# Human Writing (`human-writing`)

Every written CodeHub artifact (posts, captions, tutorials, news, tool/repo intros, video scripts) **must** pass through this skill after drafting (`post-writing` / `video-production`) and **before** `quality-review`.

The goal is genuinely natural, useful developer writing—not superficial word-swapping and not "bypassing AI detectors."

---

## 1. Ground Truth: CodeHub's Real Human Voice

From [analysis/CHANNEL_ANALYSIS.md](../../../analysis/CHANNEL_ANALYSIS.md), CodeHub's strongest historical posts read like a knowledgeable developer sharing something directly with peers:
- **Direct entry:** Starts straight with the fact, problem, or observation (`تایپ‌اسکریپت رو دارن با Go بازنویسی می‌کنن...`, `اگه دنبال ساخت یه رزومه استاندارد هستین...`)—never a warm-up paragraph.
- **Varied structure:** Short posts stay short (`2–4` lines when that's all the topic needs). Explanations flow in natural paragraphs instead of forcing every post into a `Title + 4 Emoji Bullets + CTA` mold.
- **Measured tone:** Conversational technical Persian (`نیم‌فاصله` enforced), inline English terms where normal (`Git`, `MIT`, `API`, `SSR`), zero hype.

---

## 2. AI Tells to Eliminate Completely

### Banned Phrases & Clichés
Never use (or leave in) generic AI intros/outros/transitions such as:
- `در دنیای امروز...` / `امروزه با پیشرفت فناوری...` / `در عصر حاضر...`
- `در این مقاله/پست قصد داریم...` / `بیایید نگاهی بیندازیم...`
- `نکته قابل توجه این است که...` / `شایان ذکر است که...`
- `در نهایت می‌توان گفت...` / `به طور خلاصه می‌توان نتیجه گرفت...`
- `امیدوارم این مطلب برای شما مفید باشد.`
- `اگر از X خسته شدید، Y یکی از بهترین جایگزین‌های...` (overused promotional hook)

### Structural AI Tells
- **The 4-Bullet Bold-Label Cage:** Repeating `✅ <b>عنوان بولد:</b> توضیح یک‌خطی` across posts. Replace with normal prose paragraphs, inline lists only when genuinely needed, or varied formatting.
- **Emoji-Prefixed Lines & Headlines:** Putting an emoji before every headline, bullet, and link (`🔧`, `✅`, `🔹`, `🔗`, `🌐`). Default to **zero emojis in the body** unless one genuinely adds clarity (such as `🚨` on an urgent security alert).
- **Ad-Copy Rhetorical Hooks:** Openings like `اگر از X خسته شدید، Y یکی از بهترین جایگزین‌های...` or mid-post transitions like `چرا خیلی از تیم‌ها به X مهاجرت می‌کنن؟`. Lead directly with what the tool/concept actually does or the concrete technical problem.
- **Excessive scaffolding:** Unnecessary subheadings, symmetrical 4-item lists, and redundant `🔗`/`🌐` link labels when a clean `<a href="...">GitHub</a> | <a href="...">domain.com</a>` works better.
- **Padding & obviousness:** Explaining what `Git` or `API` or `JSON` is to an `Intermediate`/`Professional` reader, or stretching a 3-line tip to look "complete."
- **Fake personal claims:** Never invent *"من خودم تستش کردم و عالی بود"* or personal anecdotes unless the author actually provided them.

---

## 3. Operating Modes, Voice Anchor & 2-Pass Cap

*(Adapted from best practices in `avoid-ai-writing`, strictly calibrated for Persian CodeHub posts.)*

- **Choose the Lightest Mode:**
  - **`edit` (preferred for strong drafts):** Patch *only* AI-sounding lines; preserve already-natural Persian sentences untouched.
  - **`rewrite` (for robotic drafts):** Rebuild structure and rhythm from the ground up while preserving all technical facts.
  - **`detect` (audit only):** List flagged patterns and line numbers without editing.
  - **`structure` (flow check):** Verify lead-first beat order, no tangent drift, and named concrete facts over vague hype.
- **2-Pass Editing Cap:** Run at most **2 editing passes** (Pass 1: targeted edit/rewrite; Pass 2: verification & repair if lint/RTL flags remain). Stop early as soon as the draft is clean.
- **Voice vs. Audience:** Keep CodeHub's **voice** (direct, calm, peer-to-peer technical Persian—never hype or forced slang) **independent** of the declared audience level (`Beginner` / `Intermediate` / `Advanced` / `General technology audience`). Anchor phrasing to published CodeHub posts rather than generic AI prose.

### 6-Axis Rewrite Checklist

When rewriting or editing a draft, check these 6 axes:

1. **Reorder Information for Impact:** Lead with the single most interesting or useful point (a concrete change, a sharp problem, or what the tool actually does), not a generic category introduction.
2. **Vary Sentence Rhythm:** Mix short, direct sentences (`6–12` words) with slightly fuller technical sentences. Cut redundant connectors (`علاوه بر این`, `همچنین لازم به ذکر است`).
3. **Choose Natural Paragraphs Over Bullet Lists:** Convert symmetrical `✅ <b>Label:</b> ...` lists into 1–2 cohesive paragraphs unless a compact list genuinely improves scannability (e.g., 3 distinct CLI commands or version changes).
4. **Calibrate to Content Type:**
   - **Tutorials:** Clear, practical, code/example-first; skip philosophical intros.
   - **News:** Factual, dated, direct; state what changed and who it affects.
   - **Tool / Website Intros:** State what problem it solves and how it works—no ad copy.
   - **GitHub Projects:** Focus on what the repo actually does, stack/license, and why it's useful.
   - **Short Posts / Facts:** Keep them short (`2–5` lines). Never pad.
5. **Preserve Technical Integrity:** Keep all code, commands, URLs, versions, licenses, and technical terms exact. If a claim in the draft is vague, unsupported, or potentially wrong, **flag it** (`[NEEDS VERIFICATION: ...]`) instead of smoothing it over with an invented explanation.
6. **Check Voice Boundaries:** Natural Persian does **not** mean forced slang, jokes, or overly casual filler. Keep it respectful, sharp, and authentic to CodeHub.

---

## 4. Self-Check & Automated Lint Before Handing Off to `quality-review`

Run the deterministic AI-pattern linter on the rewritten draft:
`python3 .agents/skills/human-writing/scripts/lint_human_writing.py drafts/<slug>/post.html`

Then hand off to `persian-rtl-formatting` (`rtl_format_check.py`) to verify no Persian paragraph or sentence begins with an English word and mixed Persian-English spans render cleanly in Telegram.

Then verify manually:
- [ ] Could a developer tell this was templated by an LLM? (If it still has a generic hook + symmetrical bold bullets, rewrite.)
- [ ] Does every sentence add new information?
- [ ] Are technical terms, code, URLs, and meaning 100% preserved?
- [ ] Are there zero invented personal experiences or unverified claims?
- [ ] Is the length proportional to the topic (short topics stay short)?
