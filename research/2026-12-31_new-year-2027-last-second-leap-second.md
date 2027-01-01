# Research Notes: The Last Second of 2026 — 10 Years Without a Leap Second & the End of `23:59:60`

- **Slug:** `2026-12-31_new-year-2027-last-second-leap-second`
- **Category:** `Software Development & Programming`
- **Primary Audience:** `General technology audience`
- **Credibility Status:** `Confirmed`
- **Event Date:** `2026-12-31` (`2026-12-31T23:59:59Z` → `2027-01-01T00:00:00Z`)
- **Publication Date:** `2026-12-31` (IERS Bulletin C 72 issued `2026-07-06`; 28th CGPM Resolution 5 adopted October 2026; event date `2026-12-31`)
- **Template:** `templates/09-programming-fact.md`

## Verified Facts (Primary Sources)

1. **Exact Unix Timestamp Rollover:**
   - `2026-12-31 23:59:59 UTC` = `1798761599`
   - `2027-01-01 00:00:00 UTC` = `1798761600` (verified via Python `datetime.datetime(..., tzinfo=timezone.utc).timestamp()`).
2. **No Leap Second at the End of 2026 (10-Year Milestone):**
   - **IERS Bulletin C 72** (issued 6 July 2026 by the Earth Orientation Center of IERS, Observatoire de Paris) confirms: *"NO leap second will be introduced at the end of December 2026."*
   - `UTC - TAI` remains `-37 s`, unchanged since `2017 January 1, 0h UTC`.
   - Therefore, the exact last second of 2026 marks **10 full years** since the last leap second ever added (`2016-12-31 23:59:60 UTC`).
3. **Why Computers Fear `23:59:60`:**
   - According to Cloudflare's official postmortem (*How and why the leap second affected Cloudflare DNS*), the `2016-12-31 23:59:60 UTC` leap second caused system clocks to step backward by one second, yielding negative elapsed-time durations in Go's `time.Now()` measurements and causing DNS query failures across affected nodes.
4. **Final New Year's Eve Before Leap Seconds Officially End:**
   - Under **Resolution 5 of the 28th CGPM (2026)** (published by BIPM, DOI `10.59161/CGPM2026RES5E`), member states decided that **continuous UTC** will become effective on **20 May 2027**, raising the maximum allowed `|UT1 - UTC|` difference to **3,600 seconds (1 hour)** — ensuring continuous UTC without single-second leap-second insertions for centuries.
   - As a result, `2026-12-31 23:59:59 UTC` is the **last New Year's Eve** before single leap seconds are formally retired.

## Editorial Analysis (Clearly Separated from Facts)

- For most people, midnight on December 31 is a countdown celebration; for servers and distributed systems, `23:59:59` used to be a recurring stress test because an unexpected `23:59:60` broke code assuming time only moves forward.
- Combining the clean rollover (`1798761599 → 1798761600`), the 10-year anniversary since the last leap second, and the upcoming May 2027 permanent retirement of leap seconds gives a super-short, memorable New Year computing fact.

## Primary Sources

- IERS Bulletin C 72 (2026-07-06): https://hpiers.obspm.fr/iers/bul/bulc/bulletinc.72
- BIPM — Resolution 5 of the 28th CGPM (2026): https://www.bipm.org/en/cgpm-2026/resolution-5
- Cloudflare Postmortem (2017-01-01): https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/
