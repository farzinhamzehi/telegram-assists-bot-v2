# Research: PaperCut NG/MF AI-Generated Zero-Day Attacks (December 2026)

- **Slug:** `2026-12-25_papercut-ai-zero-day`
- **Category:** Cybersecurity & Privacy (crossover: AI)
- **Primary Audience:** `Intermediate` (system administrators, DevOps, security engineers, developers managing enterprise/internal print infrastructure)
- **Credibility Status:** `Confirmed` (official vendor advance security notice)
- **Discovery Date:** `2026-12-25`
- **Original Publication / Event Date:** `2026-12-24` (advance advisory issued Dec 24, 2026; emergency patches scheduled Dec 28, 2026 at 23:00 UTC / Dec 29, 2026 AEDT)

## Primary & Secondary Sources

1. **PaperCut Official Advance Security Notice (Primary):**
   https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/
2. **The Hacker News (Independent Security Reporting):**
   https://thehackernews.com/2026/12/papercut-warns-of-ai-generated-attacks.html

## Verified Facts

- On December 24, 2026, PaperCut published an urgent advance security notice warning of active, targeted exploitation against internet-facing **PaperCut NG** and **PaperCut MF** application servers.
- PaperCut disclosed it received briefings from security intelligence groups and Anthropic's security research lab regarding complex, multi-step **AI-generated exploit chains**.
- Specific CVE IDs and full technical exploit details are temporarily withheld by the vendor until patches are deployed to prevent broader weaponization.
- Existing versions—including recently updated `26.0.7` and `25.0.14`—remain affected.
- Emergency security updates **version 26.0.8** and **version 25.0.15** are scheduled for release on **December 28, 2026 (23:00 UTC)** / December 29, 2026 local AEDT. Older `24.x` instances must upgrade to `26.x` and then apply `26.0.8`.
- **Unaffected products:** PaperCut Hive, Pocket, Mobility Print, and Print Deploy.
- **Immediate vendor mitigation guidance:**
  - Block public internet access to PaperCut NG/MF application servers immediately (including via reverse proxies) and restrict access to trusted internal IPs.
  - Check logs for Indicators of Compromise (IoCs), including unknown administrator accounts, unexpected privilege changes, or sudden account creation/deletion.
  - Prepare maintenance windows to apply `26.0.8` or `25.0.15` immediately upon release.

## Analysis (Editorial Context — Separated from Facts)

- **Why this matters:** Enterprise print servers often sit forgotten on corporate perimeters with high privileges and broad internal network visibility. PaperCut's disclosure shows a shifting threat model where attackers increasingly use AI tools to chain multiple lower-level flaws into viable multi-step exploits during low-staffing holiday windows.
- **Practical takeaway:** Even if a team patched earlier in December (`26.0.7` / `25.0.14`), those versions do not protect against this wave. Network isolation is the only reliable short-term defense until the December 28 UTC patches land.
