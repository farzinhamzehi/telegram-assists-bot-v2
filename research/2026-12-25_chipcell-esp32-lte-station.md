# Research Notes: ChipCell — Single-Chip 4G LTE Base Station on ESP32-S31

- **Slug:** `2026-12-25_chipcell-esp32-lte-station`
- **Category:** Hardware & Computing (also touches Open Source / Embedded / Wireless Security)
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed` (primary GitHub repository with source code, measurements, and demo photos)
- **Repository Created / Event Date:** `2026-12-21T10:00:52Z`
- **Latest Push Date:** `2026-12-22T05:55:05Z`
- **Verification Date:** `2026-12-25`
- **Canonical Primary Source:** `https://github.com/whstudio123/ChipCell`
- **License:** GPL-3.0
- **Stars / Forks (checked 2026-12-25):** 1,183 stars / 234 forks
- **Primary Language:** C (ESP-IDF firmware)

## Verified Facts

1. **Single-Chip Architecture:** ChipCell implements a working 4G LTE base station on a single **ESP32-S31** microcontroller running at 320 MHz. The same chip handles radio timing (CPU1), baseband processing (CPU0), test-SIM authentication, and IP traffic (lwIP) to serve a local HTTP page (`http://172.16.0.1/`). No external SDR or separate core network is required.
2. **Tested Devices:** Verified in separate RF-shielded lab tests (with Wi-Fi off) using an **iPhone 16** (loaded the 660-byte page and logo in Safari; registered at 7.6 s, received GET at 14.0 s including user input) and a **vivo S17t**.
3. **RF Parameters:** LTE **Band 41**, **2500 MHz**, **5 MHz TDD** (25 resource blocks, TDD configuration 1).
4. **Measured Performance (vivo S17t):**
   - Local HTTP download (8 downlink PRBs, 4 KiB body, two 60 s runs): **56.2 kbps** (7,023 B/s), 207/207 responses verified.
   - Default 660-byte page: **99.70%** verified, median **280 ms** latency (P95: 328 ms).
   - 10-minute continuous request test: **99.30%** verified overall, no board reset.
5. **Key Engineering Trick:** Rather than computing all 80,000 IQ samples per 5 ms half-frame from scratch in real time, ChipCell pre-computes and replays predictable sync signals, pilots, and system information from waveform pages, uses lookup tables, and encodes only the changing bits in random access responses. It also reverse-engineered the ESP32-S31 TX RC filter register pair (`12.27 MHz` narrow mode vs `35.69 MHz` wide mode at 60/60).
6. **Limitations & Legal Safety Warning:**
   - Supports one phone at a time; voice, SMS, general paging, and multi-user scheduling are unsupported.
   - **Strictly for authorized, RF-shielded labs.** Transmitting on licensed LTE spectrum without authorization violates telecom regulations and can interfere with public/emergency networks.

## Analysis (Why It Matters)

- Traditionally, building even a minimal LTE test cell required an external Software Defined Radio (SDR) plus a host computer running a separate core network stack (EPC).
- Fitting baseband, authentication, and an HTTP server onto a single low-cost IoT microcontroller shows how much radio headroom exists when predictable protocol parts are pre-computed and hardware registers are reverse-engineered.
- For embedded engineers and security researchers, this also reinforces the importance of RF isolation and authorized lab testing when experimenting with programmable wireless hardware.
