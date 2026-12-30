# Research Notes: SpaceX Files FCC Application for 605-Satellite Lunarlink Network

- **Slug:** `spacex-lunarlink-fcc-filing`
- **Category:** `Science & Emerging Technologies`
- **Target Audience:** `Beginner`
- **Credibility Status:** `Confirmed`
- **Template Suggestion:** `Breaking Tech News` (`templates/breaking-tech-news.md`)
- **Original Publication Date:** `2026-12-28` (FCC filing `SAT-LOA-20261228-00510`; press coverage `2026-12-29` – `2026-12-30`)
- **Event Date:** `2026-12-28` (FCC application submission; pending regulatory review)

---

## Verified Facts (Separated from Analysis)

| Claim | Primary Source URL | Cross-Check URL |
| :--- | :--- | :--- |
| SpaceX submitted FCC application `SAT-LOA-20261228-00510` for the **Lunarlink** 605-satellite lunar and cislunar communications and navigation network on December 28, 2026. | https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/3866ecc03ba957507491fcc964e45a2c | https://satnews.com/2026/12/30/spacex-files-with-fcc-for-605-satellite-lunarlink-communications-network/ |
| The 605-satellite constellation is split into **288 lunar orbiters** (circular lunar orbits for surface comms and PNT/navigation, with up to 10 carrying high-res mapping cameras) and **317 cislunar satellites** (high Earth orbits, distant retrograde orbits, cycler orbits, and 4 of 5 Earth-Moon Lagrange points). | https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/3866ecc03ba957507491fcc964e45a2c | https://newatlas.com/space-systems/spacex-lunarlink-605-satellite-system-fcc-application/ |
| Most network traffic is designed to backhaul to Earth via **optical laser links** connected to SpaceX's existing **Starlink** constellation, while **RF links** handle TT&C and user service links. | https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/3866ecc03ba957507491fcc964e45a2c | https://broadbandbreakfast.com/spacex-wants-to-build-605-satellite-communications-network-around-the-moon/ |
| Each Lunarlink satellite is designed to weigh roughly **2,500 kg**, have a **5-year design life**, and launch exclusively aboard **Starship**. | https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/3866ecc03ba957507491fcc964e45a2c | https://satnews.com/2026/12/30/spacex-files-with-fcc-for-605-satellite-lunarlink-communications-network/ |
| SpaceX requested targeted FCC regulatory waivers (including relief from standard surety bond obligations) because existing rules target Earth-orbiting systems. | https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/3866ecc03ba957507491fcc964e45a2c | https://satnews.com/2026/12/30/spacex-files-with-fcc-for-605-satellite-lunarlink-communications-network/ |

---

## Analysis (Why It Matters)

1. **Starlink-Style Infrastructure Beyond Earth:** Historically, lunar missions relied on expensive, shared Earth-based deep-space antenna arrays (like NASA's Deep Space Network) with limited bandwidth. Lunarlink proposes a dedicated commercial mesh—combining lunar GPS-like navigation (PNT) and broadband data relay—that routes traffic back to Earth through Starlink's existing orbital laser backbone.
2. **Lowering the Barrier for Lunar Missions:** SpaceX noted in the filing that university teams or commercial rover operators could eventually connect to Lunarlink as easily as setting up a Starlink terminal on Earth, supporting NASA Artemis missions and private lunar landers.
3. **Strategic Tie-In to Starship:** Because each satellite weighs ~2,500 kg and requires deep-space injection, the architecture depends directly on Starship's heavy-lift capacity (which just demonstrated full two-stage recovery on Flight 16).

---

## Explicit Caveats & Unknowns

- **Pending Approval:** The application (`SAT-LOA-20261228-00510`) is **pending FCC review** and has not yet been authorized.
- **No Timeline or Cost Disclosed:** The filing does not specify exact launch dates, deployment phases, or total project cost.
- **Regulatory Precedent:** Deep-space commercial constellations raise new spectrum-sharing and orbital-debris coordination questions with the FCC, ITU, NASA, and international partners.
