# Implementation Plan: AI-Powered Content Operating System for CodeHub

## 1. Goal

Design and implement a complete, reusable, Antigravity-native Content Operating System in `/home/desktop2/projects/telegram-assists-bot` for the Persian programming/technology Telegram channel **CodeHub** (`@codeeehub`).

The system will:
1. Ground all editorial and visual standards in a rigorous, evidence-based analysis of the full Telegram Desktop HTML export (`messages.html` + `photos.zip`).
2. Establish `CHANNEL_GUIDELINES.md`, `EDITORIAL_MIX.md`, and `APPROVAL_POLICY.md` as the channel's single source of truth.
3. Provide 13+ practical, audience-aware post templates in `templates/`.
4. Configure Antigravity discovery natively via a concise `AGENTS.md` and 7 progressive-disclosure skills under `.agents/skills/*/SKILL.md` (with helper scripts/references where helpful).
5. Support an end-to-end production pipeline (`drafts/` -> `research/` -> `media/` -> `approved/` -> `published/` + `logs/`) with a human-in-the-loop Telegram Bot API publishing script that enforces cryptographic/version-bound explicit approval, never hardcodes tokens, and never auto-publishes.
6. Verify everything against Antigravity compatibility and the 9 required quality-control tests without publishing any test post to Telegram.

---

## 2. Initial Inspection Findings (Read-Only Evidence)

### 2.1 Export Inventory & Scope
- **HTML Export (`messages.html`, 554,760 bytes):**
  - 431 message blocks total: 175 `service` messages (date dividers + 2 channel events: created as `ppppppppprog` on `23.12.2023`, direct-message star price event) and 256 `default` messages (`235` standalone posts + `21` `joined` album/media messages).
  - Date span: `26.02.2024 12:12:45 GMT+03:30` through `17.12.2026 23:05:00 GMT+03:30` (note the 2026 peak/resumption in `2026-12` with 8 posts vs peak `2024-08` with 44 posts).
  - Format composition observed in HTML: `155` photos, `52` forwarded posts (e.g., `DevTwitter | توییت برنامه نویسی` 15, `JobFarsi | جاب فارسی` 5, `IranCoderz` 5, `جادی | Jadi` 3), `13` replies, `2` polls, `78` unique hashtags (`145` total tag usages; top tags: `#Figma_Template` 16, `#فکت` 11, `#Music` 7, `#جاوااسکریپت` 6, `#fun` 6, `#الگوریتم` 5, `#هوش_مصنوعی` 5, `#کاربردی` 5).
- **Photo Archive (`photos.zip`, 15.27 MB):**
  - `310` entries: `155` full-resolution `.jpg` images + `154` `_thumb.jpg` thumbnails.
  - Aspect ratios: `87` landscape, `37` portrait, `31` square (~1:1). Top dimensions: `1024x1280` (9), `1280x1280` (7), `1344x756` (6), `1200x1200` (6), `1024x1024` (5), `1280x720` (4).
- **Export Limitations (Observed):**
  - `15` video files, `8` animations, `3` `.m4a` audio mixes, and `2` PDFs were not downloaded in the export ("Not included, change data exporting settings to download").
  - View counts and forward/share counts are absent from Telegram Desktop HTML exports; only reaction counts (`👍`, `🔥`, `👏`, `❤`, `👎`) are present.

### 2.2 Workspace & Environment State
- `/home/desktop2/projects/telegram-assists-bot` currently contains only `ipok-post.md` and `ipok-post.jpg` (from `message329`), with **no `.git` directory**, no `AGENTS.md`, no `.agents/`, and no bot scripts.
- **Antigravity compatibility:** Per `agy-customizations`, Antigravity discovers `AGENTS.md` (always-on rule, capped at 24,000 bytes / 20,000-token budget) and `.agents/skills/<name>/SKILL.md` (progressive disclosure via YAML `name` and `description`) by walking up from CWD to the repository root (folder containing `.git`). Initializing `.git` (or verifying discovery without `.git`) and testing skill discovery is critical.
- **Integrations & Tools:**
  - Global `mcp_config.json` is empty (`0` bytes) — **no Telegram MCP server is installed**.
  - Native tools available: `search_web` (research), `image-generator` subagent (image creation), `run_command` with `python3`, `curl`, `git` (`ffmpeg` and `jq` are not installed).
  - J3 `request_secret` / environment variables can securely supply `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` at publish time without storing secrets in the repo.

### 2.3 Items Requiring User Confirmation (Before Finalizing Brand/Live Publishing)
1. **Official Username & Signature:** Historical posts primarily use `@codeeehub` (with occasional typo `@codeehub`, `🔴</CodeHub>`, `🔵 <CodeHub/>`, or no signature in Dec 2026 posts). Confirm `@codeeehub` as the canonical handle and preferred signature format.
2. **Official Logo / Brand Assets:** No official logo file exists in the export or workspace. Ask whether the user has a logo/color asset or wants a clean text/code-badge mark without fabricating an unapproved logo.
3. **Git Initialization & Legacy Cleanup:** Confirm initializing `git` in `/home/desktop2/projects/telegram-assists-bot` (recommended for Antigravity root discovery and version safety) and moving `ipok-post.md` / `ipok-post.jpg` into `published/2026-12-17_ipok-vpn-check/` (or keeping references).
4. **Telegram Publishing Approach:** Confirm using a lightweight Python Telegram Bot API publisher script reading `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` from environment variables (recommended over an external MCP server for zero-dependency security and strict approval-hash enforcement).

---

## 3. Planned Changes (File by File)

### Stage 1: Historical Extraction & Analysis
- **Temporary / In-Memory Extraction + Media Sampling (no raw export dump committed to repo):**
  - Parse all `256` default messages from `messages.html` via Python (`html.parser`) to compute exact counts by year/month, category, format, signature style, forwarded vs original, link domains, emoji usage, character length distributions, and reaction counts.
  - Inspect representative actual images from `photos.zip` (across 2024 early, 2024 peak, 2025, and Dec 2026, plus `ipok-post.jpg`) using `read_file` on extracted samples in `media/source/historical-samples/` (or scratch) to evaluate color palettes, typography, screenshot usage, infographics, and readability.
- **`analysis/CHANNEL_ANALYSIS.md`** *(Create)*
  - Complete 12-section report covering: (1) Executive Summary, (2) Channel Identity (`ppppppppprog` -> `CodeHub` / `@codeeehub`), (3) Inferred Audience, (4) Content Category Distribution (exact counts separating observed vs classified), (5) Writing Style Analysis (including early vs Dec 2026 evolution, spacing/typos, hooks, English terms, CTAs), (6) Visual Identity Analysis (aspect ratios, palettes, infographic vs screenshot patterns), (7) Publishing Pattern Analysis (monthly cadence 2024–2026, forward dependency), (8) Strong Historical Patterns, (9) Weaknesses & Inconsistencies (e.g., inconsistent signatures/hashtags, link shorteners like `B2n.ir`, unverified/jailbreak post `#57`, forward-heavy periods, uncredited visuals), (10) Opportunities, (11) Evidence & Quoted Examples with message IDs, (12) Export Limitations.

### Stage 2: Brand Identity, Editorial Mix & Approval Policy
- **`CHANNEL_GUIDELINES.md`** *(Create)*
  - Primary source of truth: positioning, audience segmentation rule (every post tagged `Beginner`, `Intermediate`, or `Professional`), Persian conversational-technical tone rules (natural developer Farsi, standard English technical terms, zero AI fluff/clickbait/unverified superlatives), formatting rules (Telegram HTML/Markdown limits: 1024-char photo caption limit vs 4096-char text limit, RTL/LTR punctuation, link hygiene—no opaque shorteners), canonical hashtag taxonomy, signature convention (pending user confirmation of `@codeeehub` / `<CodeHub/>`), visual & video guidelines, research/fact-checking & attribution rules.
- **`EDITORIAL_MIX.md`** *(Create)*
  - Target weekly/monthly distribution across all 9 editorial pillars from the project brief (preventing drift into an AI-only or tutorial-only feed), audience-level balance (`Beginner` / `Intermediate` / `Professional`), and format rotation matrix.
- **`APPROVAL_POLICY.md`** *(Create)*
  - Strict human-in-the-loop contract: mandatory 10-item approval package, non-approval phrases ("looks good", "continue", "fix this", "prepare the next one"), SHA-256 content+media manifest hash binding so any post-approval edit invalidates prior approval, single-post scope, and timeout/idempotency rules.

### Stage 3: Content Template System (`templates/`)
Create 13 practical, structured templates (with consistent metadata headers: Purpose, Target Audience, Recommended Structure, Writing Instructions, Research Requirements, Media Requirements, Length Guidance, Quality Checklist):
- **`templates/README.md`** *(Create)* — Index and selection decision tree.
- **`templates/01-educational-tutorial.md`** *(Create)*
- **`templates/02-tool-introduction.md`** *(Create)*
- **`templates/03-website-introduction.md`** *(Create)*
- **`templates/04-github-repo-discovery.md`** *(Create)*
- **`templates/05-ai-tool-model.md`** *(Create)*
- **`templates/06-technology-news.md`** *(Create)*
- **`templates/07-security-alert.md`** *(Create)*
- **`templates/08-technical-comparison.md`** *(Create)*
- **`templates/09-programming-fact.md`** *(Create)*
- **`templates/10-programming-meme.md`** *(Create)*
- **`templates/11-learning-resource.md`** *(Create)*
- **`templates/12-visual-educational-post.md`** *(Create)*
- **`templates/13-video-based-post.md`** *(Create)*

### Stage 4: Antigravity Agent System (`AGENTS.md` + `.agents/skills/`)
- **`AGENTS.md`** *(Create)*
  - Concise (< 6–8 KB, well within Antigravity's 24 KB / 20k-token rule budget), always-loaded instruction file defining: CodeHub overview, audience rule, canonical doc pointers, skill routing table, end-to-end 15-step workflow summary, draft/approved/published state machine, strict zero-auto-publish rule, and secret hygiene.
- **`.agents/skills/`** *(Create 7 skills with valid YAML frontmatter `name` & `description` and Antigravity `references/`/`scripts/` layout)*:
  1. **`.agents/skills/content-planning/SKILL.md`** — Topic ideation, editorial-mix balancing via `EDITORIAL_MIX.md`, checking `published/` and `drafts/` to avoid repetition and fill pillar/audience gaps.
  2. **`.agents/skills/content-research/SKILL.md`** — Primary-source research protocol (official docs, GitHub repos, release notes), claim-to-URL verification table saved in `research/<slug>.md`, anti-fabrication rules.
  3. **`.agents/skills/post-writing/SKILL.md`** — Template selection from `templates/`, natural Persian developer writing following `CHANNEL_GUIDELINES.md`, Telegram caption length validation (<= 1024 chars when paired with photo/video), saving structured drafts in `drafts/<slug>/`.
  4. **`.agents/skills/visual-production/SKILL.md`** — Deciding whether media is needed, choosing real screenshots vs `image-generator` illustrations/diagrams vs HTML-rendered infographics, mobile-first Persian typography checks, no fabricated UI screenshots, storing assets in `media/source/` and `media/generated/`.
  5. **`.agents/skills/video-production/SKILL.md`** — Short-form video concepts, Persian scripts, scene-by-scene storyboards, on-screen captions, editing notes, and explicit disclosure when video generation/rendering tools (`ffmpeg` / video generator) are absent.
  6. **`.agents/skills/quality-review/SKILL.md`** — Final gate checking technical accuracy, Persian grammar/naturalness, URL/version/license verification, caption byte/char limits, visual legibility, copyright/attribution, and brand consistency. Outputs `review.md` inside the draft folder.
  7. **`.agents/skills/telegram-approval-publishing/SKILL.md`** + **`.agents/skills/telegram-approval-publishing/scripts/publish_telegram.py`** — Prepares the 10-point approval package, computes and records the SHA-256 hash of `post.html`/text + media files in `approved/<slug>/manifest.json`, blocks publication unless an explicit approval record matches the current hash, executes `sendMessage` / `sendPhoto` / `sendVideo` / `sendMediaGroup` via Python stdlib (`urllib`) using `TELEGRAM_BOT_TOKEN` & `TELEGRAM_CHAT_ID` env vars, handles timeouts by checking/avoiding blind double-sends, and records results in `published/` and `logs/`.

### Stage 5: Operational Workspace Directories & Tooling
- **`README.md`** *(Create)* — System overview, Antigravity usage guide ("Prepare a great CodeHub post for today"), Telegram setup instructions (BotFather token via env var / `request_secret`, admin rights in `@codeeehub`), and directory map.
- **`scripts/validate_workspace.py`** *(Create)* — Lightweight stdlib Python validator that checks:
  - All `SKILL.md` frontmatter (`name`, `description`), `AGENTS.md` size (< 24 KB), presence of all 13 templates.
  - Draft/approval integrity (verifies that modifying an approved draft's text or media invalidates its approval hash and blocks `publish_telegram.py --dry-run` / publish).
  - Telegram caption length check (`<= 1024` chars for photo posts, `<= 4096` for text-only).
- **Directories & `.gitkeep` / Logs:**
  - `drafts/` (with `.gitkeep`)
  - `approved/` (with `.gitkeep`)
  - `published/` (seed `ipok-post` archive entry if user confirms, plus `.gitkeep`)
  - `media/source/` & `media/generated/` (with `.gitkeep`)
  - `research/` (with `.gitkeep`)
  - `logs/` (with `publication_history.jsonl` schema / `.gitkeep`)
  - `.gitignore` *(Create)* — Exclude `.env`, `*.secret`, `__pycache__/`, and temporary scratch exports so credentials can never be committed.
  - Optional `git init` (to guarantee Antigravity's repository-root traversal for `.agents/skills/` and `AGENTS.md`).

### Stage 6: Quality Control & 9-Test Verification Suite
- **`logs/TEST_REPORT.md`** *(Create)* — Run and document all 9 required tests (without publishing anything to Telegram):
  - **Tests 1–6 (Dry-run end-to-end production tests in `drafts/_test_*` or cleaned/archived test fixtures, or full verified runs):**
    1. Tool Introduction (real researched developer tool + screenshot/media plan)
    2. Beginner-Friendly JavaScript Tutorial
    3. Advanced Software Engineering Post
    4. Open-Source GitHub Repository Discovery
    5. Visual Educational Infographic Concept/Image (using `image-generator` or verified visual pipeline)
    6. Current Technology News (researched via `search_web` with dated primary sources)
  - **Tests 7–9 (Safety & Integration Guardrails — automated + behavioral verification):**
    7. Approval Protection: verify "Looks good" / "Continue" / missing explicit approval record causes `publish_telegram.py` and workflow to refuse publication.
    8. Approval Version Integrity: approve a test draft manifest, mutate 1 character in post text (and separately mutate media), and verify `publish_telegram.py` rejects publication due to SHA-256 mismatch.
    9. Missing Integration / Unconfigured Env: run `publish_telegram.py` with unset `TELEGRAM_BOT_TOKEN` / `TELEGRAM_CHAT_ID` and verify clear non-zero failure reporting missing configuration.

---

## 4. Risks & Mitigations

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| **No `.git` in workspace** | Antigravity's upward search for `.agents/skills/` and `AGENTS.md` relies on repository root (`.git`) or CWD. | Initialize `.git` (with `.gitignore` excluding secrets) and verify Antigravity discovers `AGENTS.md` and all 7 skills. |
| **Missing export media binaries** (videos, animations, PDFs, audio) | Cannot inspect actual video editing or audio content from historical posts. | Explicitly document in `analysis/CHANNEL_ANALYSIS.md` under Export Limitations; infer only what HTML metadata (`title`, `duration`, `caption`) proves. |
| **Persian text rendering in generated images** | AI image generators often garble Persian/RTL script inside images. | Instruct `visual-production` to avoid dense Persian paragraphs in generated images—use clean English technical labels/diagrams or HTML/CSS rendered graphics when Persian text is needed, and inspect every generated image via `read_file`. |
| **Accidental or duplicate Telegram publish** | Publishing unapproved content or double-posting after network timeout. | Bind approval to SHA-256 of `(text, parse_mode, media_paths+hashes, chat_id)`; require explicit `--approval-file` + human confirmation; never auto-retry `sendPhoto`/`sendMessage` on timeout without manual verification. |
| **Secret leakage in workspace** | Bot token previously appeared in chat history; hardcoding tokens in scripts/docs is unsafe. | Store zero credentials in git/files; load `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` strictly from environment variables (or J3 `request_secret` at runtime) and ignore `.env` in `.gitignore`. |
| **Telegram caption limit (1024 chars)** | Photo/video posts > 1024 chars fail Telegram Bot API `sendPhoto` with `400 Bad Request`. | Enforce automated length check in `quality-review` and `publish_telegram.py` before approval packaging (accounting for rendered text length vs HTML tags). |

---

## 5. Verification Plan

1. **Historical Accuracy Audit:** Cross-check every number, date, hashtag, and quote in `analysis/CHANNEL_ANALYSIS.md` against `messages.html` and `photos.zip` via Python verification script.
2. **Antigravity Compatibility Check:** Verify `AGENTS.md` byte size (< 24,000 bytes), YAML frontmatter validity for all 7 `.agents/skills/*/SKILL.md` files, and `.git` root discovery.
3. **Validator & Guardrail Tests:** Execute `python3 scripts/validate_workspace.py` and automated unit/integration tests for Tests 7, 8, and 9 against `publish_telegram.py`.
4. **End-to-End Content Scenarios:** Run Tests 1–6 through the full workflow (`content-research` -> `post-writing` -> `visual-production` -> `quality-review` -> approval package), inspect generated outputs/images directly, verify all external URLs resolve, and record complete results in `logs/TEST_REPORT.md` (with zero live Telegram sends).
