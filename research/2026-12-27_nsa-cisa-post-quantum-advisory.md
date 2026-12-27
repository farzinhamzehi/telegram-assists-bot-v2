# Research Notes: NSA & CISA Post-Quantum Cryptography Advisory (PP-26-4956)

- **Slug:** `2026-12-27_nsa-cisa-post-quantum-advisory`
- **Pillar / Domain:** Cybersecurity & Privacy
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed`
- **Event / Publication Date:** December 2, 2026 (NSA Press Release & PP-26-4956 PDF dated Dec 1–2, 2026; Joint ONCD/NSA/CISA statement Dec 2, 2026)
- **Upcoming Milestone:** January 1, 2027 procurement gate requiring new National Security System (NSS) acquisitions to support CNSA 2.0 (ML-KEM-1024, ML-DSA-87) under CNSSP 15 / Executive Order 14412.

## Primary Sources (Canonical URLs)
1. [NSA Press Release — Immediate Transition to PQC](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
2. [CISA / ONCD / NSA Joint Statement (Dec 2, 2026)](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)
3. [NSA Cybersecurity Advisory PP-26-4956 PDF](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)

## Verified Facts
- On December 2, 2026, ONCD, NSA, and CISA issued a joint statement noting that frontier AI ("Super Intelligence") models solved complex mathematical problems and uncovered underlying mathematical weaknesses affecting some legacy/current cryptographic systems.
- The U.S. government clarified these discoveries do **not** present an immediate, widespread crisis or break NIST-approved PQC standards (such as ML-KEM / ML-DSA), but they compress previously expected 2030s migration timelines.
- Alongside the joint statement, NSA released advisory **PP-26-4956** (*Immediate Actions to Push Toward Post-Quantum*) listing six practical actions:
  1. Build a complete cryptographic inventory (TLS, IPsec, SSH, PKI, code signing, firmware).
  2. Move TLS services to **TLS 1.3** with approved PQC/hybrid key-exchange profiles.
  3. Stand up PQC-ready Certificate Authorities (CAs) and roots of trust.
  4. Reissue certificates and re-sign code with PQC signatures.
  5. Upgrade software and firmware to support **CNSA 2.0** (ML-KEM-1024, ML-DSA-87).
  6. Isolate and monitor legacy non-upgradable systems.
- Starting **January 1, 2027**, new NSS acquisitions must support CNSA 2.0 algorithms.
- Major tech companies (Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle) echoed the call to accelerate PQC migration.

## Analysis (Clearly Separated from Facts)
- **Why It Matters for Engineers & Teams:** PQC is no longer a distant 2030s roadmap item. With only days left before the January 2027 federal procurement gate and active "Harvest Now, Decrypt Later" threats, engineering teams managing internet-facing TLS endpoints, internal PKI, or firmware signing should immediately audit where RSA/ECDSA are hardcoded and plan hybrid TLS 1.3 rollouts.
- **Note on Timeliness:** The advisory was published Dec 2, 2026, and is framed explicitly with its exact date and the imminent **January 1, 2027** compliance milestone (5 days from publication on Dec 27, 2026).
