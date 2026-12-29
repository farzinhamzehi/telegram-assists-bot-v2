# Research Notes: Telegram Open-Sources TinyASR

- **Slug:** `2026-12-29_telegram-tinyasr-open-source`
- **Category:** `Artificial Intelligence`
- **Target Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`
- **Original Initial Release Date:** `2026-12-17` (Hugging Face initial commit `2026-12-17T14:54:31Z`; crates.io upload `2026-12-16`)
- **Latest Official Update / Event Date:** `2026-12-28` (`LICENSE-EXCEPTION.md` added under GPL-3.0 Section 7 for app stores on `2026-12-28T22:47:30Z` on Hugging Face and `2026-12-28T22:38:31Z` on GitHub)
- **Publication Date (for `meta.json`):** `2026-12-28`

---

## Verified Facts Table

| Claim | Primary Source URL | Cross-Check URL |
| :--- | :--- | :--- |
| Official Hugging Face repository `TelegramMessenger/TinyASR` provides quantized INT4 runtime models (`*.tzf.gz`, 38 ASR packs) and float32 `.safetensors` checkpoints for 75 languages & script variants | https://huggingface.co/TelegramMessenger/TinyASR | https://github.com/dkaraush/tinyasr |
| Model download size is ~30–38 MiB gzipped per language pack (~46 MB loaded in RAM, keeping INT4 weights quantized in memory) | https://huggingface.co/TelegramMessenger/TinyASR | https://github.com/dkaraush/tinyasr |
| Persian (`fa`) model pack is **34.2 MiB**, scoring **5.5% WER / 1.9% CER** on FLEURS and **11.7% WER / 3.1% CER** on Common Voice 17 | https://huggingface.co/TelegramMessenger/TinyASR | https://dkaraush.github.io/tinyasr/benchmark.html |
| Written as a multi-threaded Rust library with C API and WebAssembly (SIMD128) support, plus SIMD kernels for ARM (`i8mm`, `dotprod`, NEON) and x86_64 (`AVX-512 VNNI`, `AVX-VNNI`, `AVX2`, `AVX`) | https://github.com/dkaraush/tinyasr | https://huggingface.co/TelegramMessenger/TinyASR |
| On-device speeds (full-context second pass, `beam=4`): ~39× realtime on Samsung Galaxy Z Fold7, ~120× realtime on Apple Silicon M5 Pro (4 threads), ~60× realtime in Chrome on M5 Pro (4 threads) | https://huggingface.co/TelegramMessenger/TinyASR | https://github.com/dkaraush/tinyasr |
| Includes live streaming + full-context second pass, automatic punctuation/capitalization, word timestamps, `tinypar` (700 KB paragraph splitter), Silero VAD (MIT), and `tinylid` (~4 MiB, 78-language spoken language ID) | https://huggingface.co/TelegramMessenger/TinyASR | https://github.com/dkaraush/tinyasr |
| Licensed under GNU GPL-3.0 or later, with an App Store license exception (`LICENSE-EXCEPTION.md`, added `2026-12-28`) granting Section 7 permission for digital app store distribution while retaining GPL source-sharing obligations | https://huggingface.co/TelegramMessenger/TinyASR/blob/main/LICENSE-EXCEPTION.md | https://github.com/dkaraush/tinyasr |
| Used in production reference integration in `Telegram-Android` for voice/video captioning and live dictation | https://huggingface.co/TelegramMessenger/TinyASR | https://github.com/TelegramMessenger/Telegram-Android |

---

## Analysis (Separated from Facts)

- **Why It Matters for Developers:** Most competitive multilingual ASR models (such as Whisper variants) still require hundreds of megabytes to gigabytes of storage or cloud APIs for reliable quality. TinyASR demonstrates that INT4-quantized Zipformer/Zapformer architectures paired with handwritten SIMD kernels can deliver production-grade offline transcription—including punctuation, VAD, and language detection—inside ~34 MB on phones and directly inside web browsers via WebAssembly.
- **Relevance to Persian-Speaking Engineers:** Official native support for Persian (`fa`) at 34.2 MiB with 5.5% WER on FLEURS (and float32 checkpoints plus QAT fine-tuning scripts included) makes TinyASR immediately practical for offline Persian voice notes, dictation, and accessibility apps.
- **Key Licensing Caveat:** Because TinyASR (code and model weights) is released under **GPL-3.0**, commercial or proprietary closed-source apps cannot legally embed it without complying with GPL copyleft obligations—even though the Dec 28, 2026 App Store exception removes Apple App Store / Google Play terms conflicts for GPL-compliant open-source apps.

---

## Caveats & Notes

- Although Persian tech channels circulated the story as released "today" on Dec 29, 2026, primary Hugging Face git history confirms initial public upload on `2026-12-17` with the App Store GPL-3.0 license exception committed on `2026-12-28`. Our post must avoid falsely claiming the initial launch happened on Dec 29 and instead present the exact timeline accurately.
- Benchmarks are self-reported in the official repository's benchmark suite (`FLEURS` and `Common Voice 17`); Persian has no MLKit/Apple Speech baseline listed in the official table.
