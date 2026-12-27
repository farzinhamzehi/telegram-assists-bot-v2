# Research Notes: `tiann/iDroid` — Run Unmodified iOS Natively on Android

- **Slug:** `2026-12-27_tiann-idroid-ios-on-android`
- **Pillar:** Software Development & Programming
- **Primary Audience:** Intermediate
- **Credibility Status:** Confirmed (open-source repository verified directly via GitHub API and README)
- **Repository Created:** 2026-12-09
- **Latest Push:** 2026-12-27

## Primary Sources
1. GitHub Repository: https://github.com/tiann/iDroid
2. Official Website: https://idroid.run/
3. Demo Video: https://youtube.com/shorts/Af5EwiU-crM

## Verified Facts
- **Stars / Forks:** 21,765 stars, 2,439 forks (as of 2026-12-27 GitHub API check).
- **Language / License:** C++, GPL-3.0.
- **Core Architecture:** Runs unmodified iOS directly on an Android phone's `arm64` CPU inside an ordinary app — no root, no flashing, no CPU emulation, and no hypervisor. A small replacement component named `ikernel` stands in for Apple's XNU kernel.
- **Supported Systems:** iOS 27.2.1 (iPhone 14 profile, default, 11 GB download / 50 GB free space), iPadOS 27.2.1 (iPad mini 6th gen), plus experimental macOS 27.2.1, watchOS 27.2, tvOS 27.3, and HomeView 27.3.
- **Legal/Firmware Note:** Contains no Apple software; downloads firmware directly from Apple's servers onto the user's device. Project explicitly warns it is a work in progress with rough edges.

## Editorial Analysis (Why It Matters)
- Instead of slow full-system emulation, replacing the XNU kernel interface lets Apple's unmodified arm64 binaries execute natively on Android hardware — a notable systems-engineering milestone akin to Wine-style kernel/syscall translation.
