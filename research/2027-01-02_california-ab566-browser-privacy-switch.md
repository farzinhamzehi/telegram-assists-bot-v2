# Research Notes: California Opt Me Out Act (AB 566) — Native Browser Privacy Opt-Out Switch

- **Slug:** `2027-01-02_california-ab566-browser-privacy-switch`
- **Category:** `Internet & Digital Industry`
- **Target Audience:** `Beginner`
- **Credibility Status:** `Confirmed`
- **Template Suggestion:** `Industry Analysis` (`templates/`)
- **Original Publication Date:** `2026-12-31` (news coverage by The Next Web and Engadget; law signed by Gov. Gavin Newsom in October 2025)
- **Event Date:** `2027-01-01` (effective date of California AB 566)
- **Canonical Source Links:**
  - Primary Legislative Text: `https://legiscan.com/CA/text/AB566/id/3272627`
  - Primary Regulatory Agency (CPPA): `https://privacy.ca.gov/2026/01/californias-opt-me-out-act-your-privacy-just-got-easier/`
  - Secondary Cross-Check 1 (The Next Web): `https://thenextweb.com/news/california-browser-law-do-not-sell-switch-chrome-safari`
  - Secondary Cross-Check 2 (Engadget): `https://www.engadget.com/2360471/every-web-browser-has-to-add-privacy-switch-2027/`

---

## Verified Facts

| Claim | Primary Source | Cross-Check Source |
| :--- | :--- | :--- |
| California's **Opt Me Out Act (AB 566)**, signed by Governor Gavin Newsom in October 2025, took effect on **January 1, 2027**. | `https://legiscan.com/CA/text/AB566/id/3272627` | `https://thenextweb.com/news/california-browser-law-do-not-sell-switch-chrome-safari` |
| AB 566 requires companies that develop or maintain web browsers (meeting CCPA thresholds) to include a native, easy-to-locate setting to send an **opt-out preference signal** (**Global Privacy Control / GPC**, HTTP header `Sec-GPC: 1`) instructing websites not to sell or share personal data. | `https://privacy.ca.gov/2026/01/californias-opt-me-out-act-your-privacy-just-got-easier/` | `https://www.engadget.com/2360471/every-web-browser-has-to-add-privacy-switch-2027/` |
| The law requires browsers to *provide* and explain the toggle, **not** to enable it by default; users must manually turn it on in mainstream browsers. | `https://thenextweb.com/news/california-browser-law-do-not-sell-switch-chrome-safari` | `https://www.engadget.com/2360471/every-web-browser-has-to-add-privacy-switch-2027/` |
| **Safari** added the GPC toggle on December 14, 2026 (starting in **Safari 27.3**), available everywhere, **off by default** (`Settings > Apps > Safari > Advanced > Use Global Privacy Control` on iOS/iPadOS; `Safari > Settings > Advanced` on macOS). | `https://thenextweb.com/news/california-browser-law-do-not-sell-switch-chrome-safari` | `https://www.engadget.com/2360471/every-web-browser-has-to-add-privacy-switch-2027/` |
| **Mozilla Firefox** provides the setting everywhere (`Settings > Privacy & Security > "Tell websites not to sell or share my data"`), **off by default** in standard windows but **on by default** in Private Windows. | `https://thenextweb.com/news/california-browser-law-do-not-sell-switch-chrome-safari` | `https://www.engadget.com/2360471/every-web-browser-has-to-add-privacy-switch-2027/` |
| **Microsoft Edge** offers the Global Privacy Control toggle (`Settings > Privacy, search, and services > Privacy > Global Privacy Control`), **US only**, **off by default**. | `https://thenextweb.com/news/california-browser-law-do-not-sell-switch-chrome-safari` | `https://www.engadget.com/2360471/every-web-browser-has-to-add-privacy-switch-2027/` |
| **Google Chrome** has the strictest rollout: the opt-out request toggle (`Settings > Privacy and Security > Third-Party Cookies and Site Data`) is **California-only** (tied to browser profile/location) and **off by default**. | `https://thenextweb.com/news/california-browser-law-do-not-sell-switch-chrome-safari` | `https://www.engadget.com/2360471/every-web-browser-has-to-add-privacy-switch-2027/` |
| **Brave** and **DuckDuckGo** browsers include Global Privacy Control **enabled by default** everywhere. | `https://thenextweb.com/news/california-browser-law-do-not-sell-switch-chrome-safari` | `https://www.engadget.com/2360471/every-web-browser-has-to-add-privacy-switch-2027/` |

---

## Analysis (Separated from Facts)

- **Why It Matters for Everyday Users & Developers:** Previously, opting out of data sales/sharing under privacy laws like the CCPA required clicking through cookie banners on every individual website or installing third-party extensions (such as EFF's Privacy Badger). AB 566 turns the browser itself into a standardized privacy control plane via Global Privacy Control (GPC).
- **Legal Teeth vs. Past "Do Not Track":** Unlike the voluntary "Do Not Track" (DNT) header of the 2010s that websites largely ignored without consequence, CCPA-covered businesses in California are legally required to honor GPC signals.
- **Strategic Divergence Among Browser Makers:** Privacy-focused browsers (Brave, DuckDuckGo) and Apple/Mozilla rolled out the setting globally, whereas Google and Microsoft geo-fenced their implementations (California-only for Chrome; US-only for Edge) to minimize impact on ad-tech ecosystems outside mandated jurisdictions.

---

## Caveats & Unknowns

- **Website Compliance Gap:** Sending a GPC signal does not guarantee websites obey it; browser makers are not legally liable if a site ignores the signal. A March 2026 audit by privacy firm **webXray** (reported by KQED and cited by TNW) tested nearly 7,000 California websites and found more than half did not respect GPC (and claimed Google's ad systems failed 86% of the time—a finding Google publicly disputes).
- **Scope Limitations:** AB 566 applies only to web browsers and data sale/sharing opt-outs; it does not cover AI model training opt-outs, native mobile apps outside the browser, or connected-device telemetry.
- **Bill Number Note:** Engadget's article contains a minor typo referring to the law as "SB 566" in one sentence; the official California legislative record (`legiscan.com/CA/text/AB566/id/3272627`), CPPA, and The Next Web confirm the bill is **AB 566** (Assembly Bill 566).
