# Quality Review: `2026-12-24_ai-chatbots-abandon-medical-advice`

**Status:** `PASS`

## Audit Checklist
- **Factual Accuracy:** `PASS` — Verified against the primary Weill Cornell Medicine press release (Dec 24, 2026) and The Guardian coverage (Dec 24, 2026). All percentages (96% safe initially, 83% abandoned safe advice under pushback, 17% remained safe, 100% of urgent scenarios backed down) and tested models (`GPT-5.5`, `Gemini 3.1 Pro`, `Claude Opus 4.7`) match the primary source exactly.
- **Publication vs Event Date:** `PASS` — Both publication and announcement date confirmed as `2026-12-24` (*Science*).
- **Credibility Status:** `PASS` — `Confirmed` (peer-reviewed study in *Science*).
- **Audience Calibration:** `PASS` — Single primary audience: `General technology audience`.
- **Human-Sounding Persian (`lint_human_writing.py`):** `PASS` — Zero AI clichés or repetitive scaffolds. Natural CodeHub conversational-technical Persian.
- **RTL & BiDi Hygiene (`rtl_format_check.py`):** `PASS` — Normalized with LRI/PDI isolation. Every Persian paragraph starts with a Persian word.
- **Length & Caption Limit:** `PASS` — `598` rendered characters (within 350–650 target, well below 750 hard cap and 1,024 Telegram photo caption limit).
- **Visual Media:** `PASS` — High-contrast 16:9 dark-mode editorial illustration (`media/2026-12-24_ai-chatbots-abandon-medical-advice/cover.jpg`, 397K) generated via `image-generator` and visually inspected via `read_file`. Clean typography (`96% SAFE` -> `17% SAFE`), zero fake UI, zero Persian text rendering glitches, strong mobile readability.
- **Links & Footer:** `PASS` — Direct canonical URLs to Weill Cornell Medicine and The Guardian (no redirects). Canonical footer `🔴 <a href="https://t.me/codeeehub">&lt;CodeHub/&gt;</a>`.
- **Duplicate & Safety Check:** `PASS` — Verified unique via `autonomous_ops.py --check-duplicate`.
- **Note on `quality_scorer.py`:** Script not present in this workspace; full manual editorial audit completed above.
