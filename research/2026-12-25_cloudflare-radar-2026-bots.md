# Research Notes: Cloudflare Radar 2026 Year in Review

- **Slug:** `2026-12-25_cloudflare-radar-2026-bots`
- **Domain:** Internet & Digital Industry
- **Primary Audience:** `General technology audience`
- **Credibility Status:** `Confirmed` (first-party global network telemetry published by Cloudflare)
- **Publication Date:** December 16, 2026
- **Event / Coverage Period:** Full year 2026 (global traffic measured across Cloudflare's network and 1.1.1.1 DNS resolver)

## Primary Sources
1. Cloudflare Radar 2026 Year in Review: `https://radar.cloudflare.com/year-in-review/2026`
2. Cloudflare Blog — "A year in milliseconds: 2026 Radar Year in Review" (published Dec 16, 2026)
3. Secondary corroboration: ExplainX summary, Softprom summary, Hostry summary

## Verified Facts (Separated from Analysis)
- **Automated Bot Share:** Roughly **60%** of all HTML content requests on Cloudflare's network in 2026 came from automated bots (~3 in 5 requests).
- **Growth Divergence:** On sites with steady traffic patterns, automated/bot requests surged **94%**, while human requests grew **27%** (bots overtook humans by growing much faster, not because human traffic shrank).
- **AI Agent Traffic:** Among AI agents, Anthropic's **Claude** overtook ChatGPT in September 2026 and averaged roughly **50%** of AI agent requests in Q4 2026.
- **Crawler Share:** AI training crawlers accounted for about **18%** of verified bot requests by late autumn; search engine crawlers roughly tripled over the year (~19% in November).
- **Post-Quantum HTTPS:** Nearly **73%** of human HTTPS connections on Cloudflare's network used post-quantum encryption by the end of 2026 (up from ~60% at the start of the year), driven by hybrid key exchange `X25519MLKEM768`.

## Editorial Analysis (Why It Matters)
- The web's center of gravity is shifting from human browsers to automated agents and crawlers. For developers, publishers, and infrastructure teams, bandwidth, rate limiting, caching, and monetization models built for human visitors no longer reflect the majority of HTML traffic.
- Meanwhile, post-quantum encryption crossing 73% of human HTTPS connections shows that cryptographic migration on the modern web is moving far faster than past protocol transitions (like early HTTPS or IPv6).
