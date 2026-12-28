# Research Notes: The Browser Company Officially Shuts Down Arc Browser Desktop Apps

- **Slug:** `2026-12-28_arc-browser-shutdown-dia`
- **Category:** `Internet & Digital Industry` (rolling 30-post share prior to publish: **1/30 = 3.3%**, target 5–10% — most under-represented domain)
- **Primary Audience:** `General technology audience`
- **Credibility Status:** `Confirmed`
- **Template Suggestion:** `templates/breaking-news.md` (or `Industry Analysis`)
- **Initial Announcement Date:** `2026-10-22` (article created `2026-10-21T14:05:15Z`)
- **Publication / Last Updated Date (Primary Source):** `2026-12-22` (`2026-12-22T14:55:59Z`)
- **Actual Event Date:** `2026-12-22` (6 days prior to `2026-12-28` — fresh & within the 10-day window)

## Canonical Source Links

1. **Primary — Official Arc Sunset Timeline & Notice:**
   `https://resources.arc.net/hc/en-us/articles/44412972248471-Arc-Sunset-Key-Dates-and-What-to-Expect`
   *(Verified via official Zendesk Help Center API: `/api/v2/help_center/en-us/articles/44412972248471.json`, HTTP 200, updated `2026-12-22T14:55:59Z`.)*
2. **Primary — Official Arc Sunset FAQ:**
   `https://resources.arc.net/hc/en-us/articles/44413577819159-Arc-Sunset-Frequently-Asked-Questions`
   *(Verified via official Zendesk Help Center API: `/api/v2/help_center/en-us/articles/44413577819159.json`, HTTP 200, updated `2026-12-22T14:55:59Z`.)*
3. **Primary — Official Farewell Landing Page:**
   `https://arc.net/` *(HTTP 200 — displays "Thank you for using Arc" and migration guide to Dia.)*
4. **Primary — Official Dia Download Page:**
   `https://www.diabrowser.com/download` *(HTTP 200)*
5. **Secondary Cross-Check — Wikipedia (`Arc (web browser)`):**
   `https://en.wikipedia.org/wiki/Arc_(web_browser)` *(HTTP 200 — confirms `discontinued = Yes on 22 December 2026`, `developer = The Browser Company (Atlassian)`, and original general availability release `2023-07-25`.)*
6. **Secondary Cross-Check — Acquisition & Industry Reporting:**
   Multiple reputable outlets (MacRumors, Neowin, The Next Web, Notebookcheck, TechCrunch) published coverage on `2026-12-22` confirming the desktop shutdown, deactivation of accounts, and transition to Dia.

## Verified Facts (Strictly Separated from Analysis)

| Claim | Primary Source URL | Cross-Check Source |
| :--- | :--- | :--- |
| Arc was officially sunset on **December 22, 2026**; Arc for macOS and Windows stopped working, users can no longer sign in, all Arc accounts were deactivated, and all Arc services were turned off. | `https://resources.arc.net/hc/en-us/articles/44412972248471-Arc-Sunset-Key-Dates-and-What-to-Expect` | `https://en.wikipedia.org/wiki/Arc_(web_browser)` (`discontinued = Yes on 22 December 2026`) |
| **Official rationale:** The Browser Company stated: *"Keeping a browser safe and secure has become harder and harder in the age of AI, and we could no longer keep Arc as safe and secure as it needs to be. Our security team is focusing on Dia, which we built from the ground up to protect against modern-day security attacks."* | `https://resources.arc.net/hc/en-us/articles/44412972248471-Arc-Sunset-Key-Dates-and-What-to-Expect` | TechCrunch / MacRumors coverage (`2026-12-22`) |
| **Sunset timeline:** Oct 22, 2026 (sunset announced, new accounts disabled); Nov 23, 2026 (AI features, sign-in & sync disabled in Arc Search iOS/Android); Dec 3, 2026 (AI features disabled in Arc macOS/Windows); Dec 15, 2026 (last day to request personal data copy or manual deletion); Dec 22, 2026 (full desktop shutdown & account deactivation). | `https://resources.arc.net/hc/en-us/articles/44412972248471-Arc-Sunset-Key-Dates-and-What-to-Expect` | TechCrunch / Windows Forum coverage |
| **Data deletion & export:** Personal data associated with deactivated Arc accounts will be deleted **within 30 days** (company can no longer retrieve Arc account data). If Arc is still installed locally, it opens to a signed-out screen allowing export of links, or direct import into Dia. | `https://resources.arc.net/hc/en-us/articles/44412972248471-Arc-Sunset-Key-Dates-and-What-to-Expect` | `https://resources.arc.net/hc/en-us/articles/44413577819159-Arc-Sunset-Frequently-Asked-Questions` |
| **Mobile apps (`Arc Search`):** On Dec 22, 2026, Arc Search for **Android** was removed from the Google Play Store (existing installs keep working as a basic browser). Arc Search for **iOS** remains available as a basic mobile browser without sign-in, sync, or AI features. | `https://resources.arc.net/hc/en-us/articles/44412972248471-Arc-Sunset-Key-Dates-and-What-to-Expect` | `https://resources.arc.net/hc/en-us/articles/44413577819159-Arc-Sunset-Frequently-Asked-Questions` |
| **Successor (`Dia`):** Free to download for macOS and Windows; requires a **new separate Dia account**. Chrome Web Store extensions are supported. Dia's core browser features are free and **AI features are optional**. | `https://resources.arc.net/hc/en-us/articles/44413577819159-Arc-Sunset-Frequently-Asked-Questions` | `https://arc.net/` |
| **Feature mapping (Arc → Dia):** Spaces → `Profiles`; Favorites → icon-only pinned tabs; Folders → `Pinned Tab Groups` (nested up to **7 levels** deep); Live Folders (GitHub) → `Live Groups`; Tab archiving → `Tidy Tabs` (off by default); Air Traffic Control → `Link Rules` (single-condition domain/prefix/text rules only; cannot match source app); Peek is supported in **Dia 1.59+** (macOS) and **Dia 1.9+** (Windows); Sidebar & Split View retained. | `https://resources.arc.net/hc/en-us/articles/44413577819159-Arc-Sunset-Frequently-Asked-Questions` | `https://arc.net/` |
| **Dropped Arc features (NOT in Dia):** `Boosts`, `Easels`, `Little Arc`, `TypeTravel`, and `Instant Links`. Easels and Boosts do **not** migrate. | `https://resources.arc.net/hc/en-us/articles/44413577819159-Arc-Sunset-Frequently-Asked-Questions` | — |
| **Corporate context:** Arc launched publicly on July 25, 2023. The Browser Company was acquired by **Atlassian** (deal announced Sept 2025 for **$610 million in cash**, completed Oct 2025). | `https://en.wikipedia.org/wiki/Arc_(web_browser)` | BusinessWire / TechCrunch (Sept–Oct 2025) |

## Analysis & Editorial Context (Clearly Separated from Facts)

- **Why this matters for the internet & browser ecosystem:** Arc was widely viewed as one of the most influential desktop browser redesigns of the early 2020s—popularizing vertical sidebars, Spaces, Split View, and minimalist chrome that mainstream rivals (including Chrome) later adopted. Shutting down its desktop app just over three years after public launch underscores a hard reality for software users: **even beloved independent browsers can disappear quickly when cloud-account coupling and AI-era security costs collide.**
- **Security overhead as a strategic pivot:** Shifting all security engineering onto Dia reflects a broader industry transition toward browsers built around AI workflows and tighter isolation models, especially after Atlassian's acquisition steered the company toward enterprise and knowledge-work durability.
- **No clean offline mode:** Because Arc desktop requires an active cloud account to sign in, the server shutdown immediately stopped the desktop app from functioning normally—a sharp contrast with traditional local-first browsers like Firefox or Brave.
- **Practical takeaway for readers:** Former Arc users who still have the app installed locally can still export tabs as a list of links or migrate supported structures into Dia before deleting Arc; Boosts and Easels cannot be imported.

## Caveats & Unknowns

- The exact technical claim (reported in secondary TechCrunch summaries) that CEO Josh Miller ruled out open-sourcing Arc because it shares the proprietary **Arc Development Kit (ADK)** with Dia was **not** directly verified on `resources.arc.net` or `arc.net`. Keep it framed carefully or omit if not directly citing TechCrunch's exact URL (we should stick primarily to the verified official `resources.arc.net` + `arc.net` rationale).
- Direct HTML `curl` to `resources.arc.net/hc/en-us/articles/...` returns Cloudflare HTTP 403, though the official Zendesk API JSON endpoints return HTTP 200 and confirm the exact canonical `html_url` values and `2026-12-22T14:55:59Z` update timestamps.
- No exact total active user count or retention number at shutdown was disclosed by The Browser Company.
