# Human-Writing Skill Quality Test Report (`logs/HUMAN_WRITING_TEST_REPORT.md`)

**Test Date:** 2026-12-19  
**Drafts Tested:** 6 (`_test_1_tool`, `_test_2_js_tutorial`, `_test_3_advanced_eng`, `_test_4_github`, `_test_6_news`, `2026-12-19_bruno-api-client`)

## Summary of Findings

All 6 original drafts shared classic LLM giveaways: identical `[Emoji] <b>Headline</b>` openers, promotional `"اگر از X خسته شدید..."` hooks, symmetrical `✅`/`🔹` bold-label bullets, and bloated `🔗`/`🌐` link blocks. Rewriting through `human-writing` removed those patterns while preserving 100% of technical accuracy, code snippets, licenses, and URLs, and cutting average length by **~20–30%**.

## Evaluation Matrix

| Draft | Type | Naturalness | Structure Varied? | Technical Accuracy Preserved? | Voice Balanced (No Forced Slang)? |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `_test_1_tool` (Biome) | Tool intro | High | Yes (2 clean prose paragraphs) | Yes (Rust, ESLint/Prettier, formats, MIT/Apache-2.0) | Yes |
| `_test_2_js_tutorial` (`==` vs `===`) | Beginner tutorial | High | Yes (code-first, then 2-sentence explanation) | Yes (exact JS examples + coercion semantics) | Yes |
| `_test_3_advanced_eng` (Outbox) | Senior architecture | High | Yes (problem -> mechanism -> tradeoff prose) | Yes (Dual-Write, atomic tx, Polling/Debezium, Idempotency) | Yes |
| `_test_4_github` (`uv`) | GitHub repo | High | Yes (tight 2-paragraph summary) | Yes (Astral/Ruff, Rust, `pyproject.toml`, `uv pip`, MIT/Apache-2.0) | Yes |
| `_test_6_news` (Python 3.14) | Tech news | High | Yes (factual release bullet list with `-`) | Yes (PEPs 779, 750, 649, 784, PyREPL) | Yes |
| `2026-12-19_bruno-api-client` (Bruno) | Today's post | High | Yes (direct product definition -> `.bru`/Git -> protocols) | Yes (MIT, offline, `.bru`, `git diff`, REST/GraphQL/gRPC/WS, CLI) | Yes |

## Improvements Folded Back into `human-writing/SKILL.md`
1. Added explicit **Emoji Minimalism** rule (default to zero body emojis; avoid emoji-prefixed headlines/bullets/links).
2. Added explicit ban on **Ad-Copy Rhetorical Hooks** (`اگر از X خسته شدید...`, `چرا خیلی از تیم‌ها به X مهاجرت می‌کنن؟`).
3. Standardized compact, clean link lines (`GitHub | domain.com`) instead of repetitive `🔗`/`🌐` link blocks.
