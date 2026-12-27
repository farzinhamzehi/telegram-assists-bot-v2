# Research Notes: NoModem — Software-Defined 4G LTE on a $5 ESP32-S3

- **Slug:** `2026-12-24_nomodem-esp32-s3-lte`
- **Category / Domain:** Software Development & Programming (Embedded / SDR / Open Source)
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed` (verified directly from official GitHub repository API & README)
- **Discovery Date:** `2026-12-24`
- **Original Publication / Repo Creation Date:** `2026-12-17`
- **Latest Repository Activity (`pushed_at`):** `2026-12-23T22:57:06Z`

## Primary Sources
1. Official GitHub Repository: `https://github.com/jonathanmuller/NoModem`
   - Stars: `11,148` | Forks: `1,480` | License: `AGPL-3.0` | Framework: `ESP-IDF 6.1.1`
2. Supporting Upstream Component Referenced in README: `https://github.com/ESPARGOS/esp-sdr`
3. Secondary Reporting (cross-check): Tom's Hardware / RTL-SDR / Notebookcheck coverage confirming the receive-only default, shielded-lab TX tests, and SoftSIM design.

## Verified Facts (Directly from Official Repo & API)
- Turns any standard ~$5 ESP32-S3 Wi-Fi/Bluetooth microcontroller into a software-defined 4G LTE device **without a dedicated modem chip or physical SIM card**.
- Uses raw baseband **I/Q samples** via `esp-sdr` and retunes the ESP32-S3's 2.4 GHz Wi-Fi radio to cover roughly **1840–2780 MHz** (working on 4G Band 1; partial Band 7 on 20 MHz cells).
- Implements the LTE stack using parts of **srsRAN_4G** and authentication via **SoftSIM** (`onomondo-uicc`).
- Exposes a standard ESP-IDF network interface with real **IP address, ping, DNS, encryption, and UDP/TCP sockets** (phone side).
- In the lab, functions as both a **4G phone** (9/14 milestones green) and a **4G small cell** (9/15 milestones green).
- **10 MHz** channel width is working; **20 MHz** is experimental (~85% connection rate); **5G** is scanner-only (early stage).
- **Legal/Safety Guard:** Transmitting on licensed cellular spectrum without authorization is illegal in most jurisdictions. TX code is **disabled by default** in the public build, which operates safely as a **receive-only cell scanner**; all TX tests were conducted over cables inside a shielded lab.

## Analysis (Why It Matters)
- Demonstrates the remarkable frontier of low-level software-defined radio (SDR) and hard real-time embedded optimization on commodity $5 silicon.
- Clearly separating the verified lab capability from real-world deployment/legal constraints keeps the post technically honest and useful to engineers.
