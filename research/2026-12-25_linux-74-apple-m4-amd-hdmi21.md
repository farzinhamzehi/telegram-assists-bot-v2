# Research Brief: Linux Kernel 7.4 Release

- **Slug:** `2026-12-25_linux-74-apple-m4-amd-hdmi21`
- **Primary Domain:** `Software Development`
- **Secondary Domain:** `Hardware & Computing`
- **Target Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`
- **Event Date:** `2026-12-20`
- **Coverage Date:** `2026-12-20` (checked `2026-12-25`)
- **Primary Sources:**
  - `https://www.kernel.org/` (verified via `https://www.kernel.org/releases.json`: `moniker: mainline`, `version: 7.4`, `released.isodate: 2026-12-20`)
  - `https://www.phoronix.com/news/Linux-7.4-Released`
  - `https://www.phoronix.com/review/linux-74-features`
  - `https://www.zdnet.com/tech/linux-7-4-release-torvalds/`

## Verified Facts
1. Linus Torvalds released **Linux Kernel 7.4** on **December 20, 2026**, confirmed directly via `kernel.org/releases.json`.
2. It is the final major mainline kernel release of 2026, while **Linux 7.3** holds the official 2026 LTS designation (currently at `7.3.11`).
3. **AMD HDMI 2.1 by default:** The open-source `amdgpu` driver now enables HDMI 2.1 Fixed Rate Link (FRL) support by default, unlocking native high-bandwidth display features such as 4K 120Hz, VRR/FreeSync, and Auto Low Latency Mode (ALLM) without workarounds.
4. **Initial Apple M4 & A18 Pro support:** Linux 7.4 introduces early-stage mainline bring-up and device tree support for Apple's M4 and A18 Pro silicon (early console boot stage, not yet a full desktop experience).
5. **Rust Binder replaces C:** Android's legacy C-based Binder driver was completely removed from mainline in Linux 7.4, leaving the Rust implementation as the sole option.

## Editorial Analysis (Separate from Facts)
- **Why it matters:** Enabling HDMI 2.1 by default on AMD GPUs removes one of the longest-running desktop and living-room Linux frustrations. At the same time, removing the C Binder driver in favor of Rust signals that Rust is moving from experimental side-projects inside Linux to replacing core production subsystems.
- **Caveat to preserve accurately:** Apple M4/A18 Pro support is strictly early bring-up (console boot), not ready for daily desktop use. Also clarify that 7.3 — not 7.4 — is the 2026 LTS branch.
