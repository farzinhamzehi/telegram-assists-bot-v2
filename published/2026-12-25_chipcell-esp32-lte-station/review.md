# Quality Review: `2026-12-25_chipcell-esp32-lte-station`

- **Slug:** `2026-12-25_chipcell-esp32-lte-station`
- **Category:** Hardware & Computing
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`
- **Primary Source:** `https://github.com/whstudio123/ChipCell`
- **Event Date:** `2026-12-21` (GitHub repository created)
- **Verification Date:** `2026-12-25`
- **Rendered Length:** `650` characters (within 350–650 target, well below 750 cap and 1,024 Telegram caption cap)
- **Media:** `media/generated/2026-12-25_chipcell-esp32-lte-station.jpg` (official repository demo photo from `whstudio123/ChipCell`, visually inspected via `read_file`, clear hardware + iPhone 16 LTE confirmation)
- **Intended Action:** `sendPhoto`

## Automated Gate Checks

- Duplicate Check (`autonomous_ops.py --check-duplicate`): `Unique topic` (exit 0)
- Human Writing Lint (`lint_human_writing.py`): `PASS` (exit 0)
- Persian RTL & BiDi Check (`rtl_format_check.py --normalize` & check): `PASS` (exit 0)
- Quality Scorer (`quality_scorer.py`): Not present in repository (`scripts/quality_scorer.py` absent)

## Editorial Audit

1. **Technical Accuracy:** Verified against primary GitHub repo (`whstudio123/ChipCell`, C/ESP-IDF, GPL-3.0, 1,183 stars): single ESP32-S31 microcontroller handles LTE signal transmission, test-SIM auth, and local HTTP page serving without external SDR or core network; tested on iPhone 16 and vivo S17t on Band 41; 56.2 kbps download speed; pre-computed waveform replay and TX RC filter reverse engineering.
2. **Safety / Legal Context:** Explicitly warns that the project is strictly for authorized, RF-shielded labs and unauthorized RF transmission causes interference.
3. **Tone & RTL:** Natural conversational technical Persian, proper half-spaces (`نیم‌فاصله`), zero AI clichés, no English-first Persian sentences, targeted LRI/PDI isolation applied.
4. **Links & Branding:** Direct canonical GitHub links, 3 Persian-first hashtags (`#سخت‌افزار #مخابرات #متن‌باز`), and CodeHub footer `🔴 <a href="https://t.me/codeeehub">&lt;CodeHub/&gt;</a>`.
5. **Visual Verification:** Official demo photograph inspected via `read_file`; clearly shows Espressif ESP32-S31 board alongside iPhone 16 connected via LTE loading the ChipCell page.

**Status:** `PASS`
