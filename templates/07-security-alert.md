# Template 07: Security Alert

- **Purpose:** Warn developers about active vulnerabilities, supply-chain attacks, token leaks, or privacy risks.
- **Target Audience:** `Beginner`, `Intermediate`, or `Professional` (tailor mitigation steps accordingly).
- **Length Guidance:** `550–950` chars (with visual) or `650–1,300` chars (text-only).

## Recommended Structure
1. **Alert Hook (`🚨` / `🔐`):** Clear statement of *who* is affected and *what* the risk is.
2. **How It Happens:** Concise, non-alarmist technical summary (no exploit code).
3. **How to Check & Protect Yourself (short prose paragraph, or compact `-` list only if needed):** Concrete remediation (upgrade version, rotate keys, audit dependencies).
4. **Advisory Link + Hashtags + Signature:** Official CVE/advisory/blog + `#امنیت` + `🔴 <a href="https://t.me/codeeehub">&lt;CodeHub/&gt;</a>`.

## Writing Instructions
- Never publish exploit payloads or jailbreak prompts. Focus strictly on awareness and defense.

## Research & Media Requirements
- Verify CVE IDs, affected version ranges, and official patches from vendor advisories or NVD/GitHub Security Advisories.
- Media: Clean warning graphic or text-only for urgent alerts.

## Quality Checklist
- [ ] Affected versions and official advisory verified.
- [ ] Actionable mitigation steps included.
- [ ] Zero exploit/harmful instructions.
- [ ] Passed `human-writing` rewrite and `lint_human_writing.py`.
