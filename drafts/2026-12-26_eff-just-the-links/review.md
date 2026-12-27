# Quality Review: `2026-12-26_eff-just-the-links`

**Status:** `PASS`

## Audit Checklist
- **Domain & Audience:** `Internet & Digital Industry` (secondary: `Privacy & Digital Rights`) | Primary audience: `Beginner`.
- **Credibility & Dates:** `Confirmed` | Event & publication date: `2026-12-14` | Verified directly via official `eff.org` Deeplinks blog (HTTP 200), `eff.org` press release (HTTP 200), and GitHub repo `EFForg/just-the-links` (HTTP 200, GPL-3.0, 85 stars).
- **Factual Accuracy:** Correctly states what Just the Links does (hides AI Overviews on Google and Bing via URL parameter rewriting), preserves normal layout/images/maps, collects zero personal data/search history, GPL-3.0 license, browser support, and toolbar toggle.
- **Human Writing Lint (`lint_human_writing.py`):** `PASS` — zero AI clichés or repetitive scaffolds.
- **RTL & BiDi (`rtl_format_check.py`):** `PASS` — normalized with LRI/PDI isolates; zero English-first Persian sentences.
- **Length Compliance:** `661` rendered characters (target 350–650, hard cap `<= 750` chars, photo caption cap `<= 1,024`).
- **Visual Media:** `drafts/2026-12-26_eff-just-the-links/cover.png` (1600×900 16:9 dark-mode editorial graphic) generated cleanly via headless Chrome fallback (`image-generator` returned HTTP 503 capacity error) and visually inspected via `read_file`. High contrast, crisp mobile readability, zero typos.
- **Source Links & Footer:** Direct canonical URLs to `eff.org` and `github.com/EFForg/just-the-links`; footer `🔴 <a href="https://t.me/codeeehub">&lt;CodeHub/&gt;</a>`.
- **Duplicate Check:** Confirmed `Unique topic` via both `autonomous_ops.py --check-duplicate` and direct grep of `logs/publication_history.jsonl`.
