# Research Notes: Quantum CatDV Server Zero-Days (CVE-2026-156441 & CVE-2026-156442)

- **Slug:** `2026-12-25_quantum-catdv-zero-days-cisa`
- **Category:** Cybersecurity & Privacy
- **Target Audience:** `Intermediate` (sysadmins, DevOps, security engineers)
- **Credibility Status:** `Confirmed`
- **CISA KEV Addition Date:** `2026-12-23`
- **CISA Remediation Deadline:** `2026-12-26` (per BOD 26-04 / KEV catalog)
- **Discovery Date:** `2026-12-25`

## Verified Facts (Primary & Cross-Checked Sources)

1. **Affected Product:** Quantum CatDV Server (formerly Square Box CatDV), media asset management software, versions prior to **10.8.1**.
2. **CVE-2026-156441 (CVSS 9.1, Critical):** Missing Authentication for Critical Function (CWE-306). Fails to properly restrict user account creation, allowing remote, unauthenticated attackers to create unauthorized accounts — including administrator accounts.
3. **CVE-2026-156442 (CVSS 7.7, High):** SQL Injection flaw in CatDV Server `< 10.8.1`, exploitable by authenticated users to impact data confidentiality and integrity.
4. **Active Exploitation:** Exploited in the wild as zero-days before patches were available. Attackers used CVE-2026-156441 to obtain admin access, then abused CatDV's reporting feature to write unauthorized files onto the underlying server.
5. **CISA Action:** Added to CISA's Known Exploited Vulnerabilities (KEV) Catalog on **December 23, 2026**, requiring federal agencies to patch by **December 26, 2026**.
6. **Fix:** Upgrade to **Quantum CatDV Server 10.8.1** or later, and perform forensic triage (audit admin accounts, review sign-in logs, check for unauthorized file writes).

## Analysis vs Facts

- **Analysis:** Media asset management servers often sit inside broadcast, enterprise, and government environments and hold high-value storage access. Unauthenticated admin creation paired with file-write capabilities makes immediate isolation and patching critical — not just updating the version, but checking logs and accounts for prior compromise.

## Canonical Sources

- [CISA Alert (2026-12-23)](https://www.cisa.gov/news-events/alerts/2026/12/23/cisa-adds-four-known-exploited-vulnerabilities-catalog)
- [NVD — CVE-2026-156441](https://nvd.nist.gov/vuln/detail/cve-2026-156441)
- [The Hacker News — Quantum CatDV Zero-Days](https://thehackernews.com/2026/12/hackers-exploit-two-quantum-catdv-zero.html)
