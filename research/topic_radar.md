# CodeHub Topic Radar (`research/topic_radar.md`)

- **Eligible Ranked Stories:** 4
- **Filtered / Held Back (Low-Value, Stale, or Unverified):** 0
- **Duplicates Merged:** 0

## Ranked Editorial Candidates

### 1. OpenClaw Patches Sandbox Read Bypass and OpenShell .git Escape (CVE-2026-161554, CVE-2026-161555) (Priority: 5.0/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Advanced` | **Format:** Security Alert
- **Dates:** Published `2026-12-29` | Discovered `2026-12-30`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** Two newly disclosed vulnerabilities in OpenClaw (through v2026.12.23) allow sandboxed AI agents to bypass Codex read policies via symlinks (CVE-2026-161554, CVSS 6.8) and escape the OpenShell sandbox to read/write host .git and hooks directories (CVE-2026-161555, CVSS 8.6).
- **Why It Matters:** As developers run autonomous AI coding agents locally inside sandboxes, filesystem bridge and symlink bugs can turn an isolated agent into a direct host code-execution vector via .git/hooks.
- **Editorial Angle:** Explain how OpenShellFsBridge mirror exclusion bypass and copySandboxPath symlink resolution expose host Git credentials and hooks, and what operators must patch immediately.
- **Sources:** https://www.cve.org/CVERecord?id=CVE-2026-161555, https://www.cve.org/CVERecord?id=CVE-2026-161554, https://nvd.nist.gov/vuln/detail/cve-2026-161554, https://github.com/openclaw/openclaw/pull/233642, https://github.com/openclaw/openclaw/pull/233655

### 2. Public DoS PoC Emerges for Critical Windows Kerberos RCE Flaw (CVE-2026-132566) (Priority: 4.7/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Advanced` | **Format:** Security Alert
- **Dates:** Published `2026-12-27` | Discovered `2026-12-30`
- **Scores:** Importance `5/5`, Recency `4/5`, Credibility `Confirmed`
- **Summary:** A public Denial-of-Service PoC emerged in late December 2026 for CVE-2026-132566 (CVSS 9.8), an unauthenticated out-of-bounds write vulnerability in Windows Kerberos KDC capable of crashing unpatched Domain Controllers.
- **Why It Matters:** With a CVSS 9.8 network-exploitable flaw and public crash PoCs circulating, unpatched Active Directory Domain Controllers face immediate availability and RCE risk.
- **Editorial Angle:** Detail the unauthenticated network vector in Windows Kerberos KDC, why the new DoS PoC raises urgency, and immediate patching/port-88 segmentation steps.
- **Sources:** https://www.cve.org/CVERecord?id=CVE-2026-132566, https://nvd.nist.gov/vuln/detail/CVE-2026-132566, https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132566

### 3. XWiki Platform Discloses Multiple RCE and CSRF Vulnerabilities (CVE-2026-149710, CVE-2026-161905) (Priority: 4.45/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Intermediate` | **Format:** Security Alert
- **Dates:** Published `2026-12-29` | Discovered `2026-12-30`
- **Scores:** Importance `4/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** XWiki Platform disclosed multiple high and critical security advisories on December 29, 2026, including guest RCE via Panels.EditTranslations (CVE-2026-149710, CVSS 9.2) and CSRF privilege escalation (CVE-2026-161905, CVSS 8.6), patched in 16.10.18, 17.10.10, and 18.4.1.
- **Why It Matters:** Enterprise wikis often store internal documentation and credentials; unauthenticated or low-privilege RCE flaws require prompt upgrades across supported LTS branches.
- **Editorial Angle:** Summarize the newly disclosed XWiki RCE/CSRF advisories and the exact patched versions across 16.x, 17.x, and 18.x branches.
- **Sources:** https://github.com/xwiki/xwiki-platform/security/advisories, https://blog.ostorlab.co/xwiki-edit-translations-rce-cve-2026-149710.html, https://www.cve.org/CVERecord?id=CVE-2026-161902

### 4. Stably AI Orca Surges Past 180k Stars with v1.4.326 Multi-Agent IDE & External Handoffs (Priority: 4.15/5.0)
- **Category:** Software Development & Programming | **Target Audience:** `Intermediate` | **Format:** Technical Explainer
- **Dates:** Published `2026-12-28` | Discovered `2026-12-30`
- **Scores:** Importance `4/5`, Recency `4/5`, Credibility `Confirmed`
- **Summary:** Open-source Agent Development Environment Orca (stablyai/orca) surged past 180k+ GitHub stars in late December 2026 alongside v1.4.326, adding a unified workspace sidebar and external bot-question handoffs to Telegram, GitLab, Linear, and Jira.
- **Why It Matters:** Developer tooling is shifting from single-editor copilots to multi-agent orchestration IDEs that run parallel Claude Code and Codex fleets across isolated Git worktrees.
- **Editorial Angle:** Highlight how Orca orchestrates parallel coding agents in isolated Git worktrees with mobile/Telegram handoffs and why multi-agent ADEs are trending.
- **Sources:** https://orca.dev/, https://orca.dev/changelog, https://github.com/stablyai
