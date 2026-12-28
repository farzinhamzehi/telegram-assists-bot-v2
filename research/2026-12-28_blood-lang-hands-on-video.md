# Research Notes: Blood Language — Hands-On Impression & Video Showcase

- **Slug:** `2026-12-28_blood-lang-hands-on-video`
- **Category:** `Software Development & Programming`
- **Primary Audience:** `Intermediate`
- **Credibility Status:** `Confirmed` (primary site, GitHub release `v0.0.25`, and attached video inspected)
- **Event Date:** `2026-12-28` (channel owner's hands-on post + video submission)
- **Publication Date:** `2026-12-27` (`v0.0.25` patch release on GitHub)
- **Prior Channel Coverage:** `published/2026-12-25_anomalyco-blood-language` (news coverage of star milestone on `2026-12-25`), `published/2026-12-26_bloodshot-code-first-film-studio`, `published/2026-12-27_blood-browser-mcp`. This draft is a distinct follow-up featuring the channel owner's personal reaction and attached video.

## Verified Primary Sources
- Official Website: https://blood-lang.org/
- Latest Release (`v0.0.25`, `2026-12-27`): https://github.com/anomalyco/blood/releases/tag/v0.0.25
- Attached Video: `media/source/2026-12-28_blood-lang-demo.mp4` (`852x480`, AV1 + AAC, `220.9s`, `19.26 MB`)

## Verified Facts
| Claim | Primary Source | Verification Note |
| :--- | :--- | :--- |
| Blood is an open-source systems programming language created by Anomaly (Kit Langton / OpenCode team) | `https://blood-lang.org/`, `https://github.com/anomalyco/blood/releases/tag/v0.0.25` | Cross-checked with `research/2026-12-25_anomalyco-blood-language.md` |
| Compiles to native binaries and WebAssembly with compile-time ownership checks, no GC, and no lifetime annotations | `https://blood-lang.org/` | Documented in official site & README |
| Typed effects / explicit capabilities allow swapping services (e.g., filesystem, clock) in tests | `https://blood-lang.org/` | Documented on official site |
| Latest release as of `2026-12-28` is `v0.0.25` (published `2026-12-27`, patch release fixing 5 regressions from `v0.0.24`, no new breaking changes) | `https://github.com/anomalyco/blood/releases/tag/v0.0.25` | Confirmed via web search of GitHub release notes |
| Video shows a 1-billion-rows benchmark comparison frame (`ONE BILLION ROWS`, `0 UNSAFE`, `BLOOD 0.79 s` vs `FAST_1BRC 1.15 s`) and an animated 3D character intro | `media/source/2026-12-28_blood-lang-demo.mp4` (`t=4s`, `t=10s`, `t=45s`, `t=90s`, `t=140s`, `t=185s` inspected via headless Chrome frame extraction) | Self-reported benchmark in the video; **not** independently reproduced by CodeHub |
| Early `pre-alpha` status; no backward compatibility before `1.0`, known ownership-checker gaps, and unaudited cryptography/TLS (`not for production`) | `https://blood-lang.org/`, `https://github.com/anomalyco/blood/releases/tag/v0.0.25` | Stated explicitly by maintainers |
| Channel owner's personal note: *"باهاش یه تست کوچیک نوشتم. یک جمله فقط میشه گفت، پوووووف."* | User request (`2026-12-28`) | Authentic author-supplied reaction |

## Analysis (Separated from Facts)
- **Why It Matters:** Many developers love Rust's performance and compile-time safety guarantees but find lifetime annotations and incremental compile times painful. Blood explores an alternative path (mutable value semantics + single ownership + typed effects + fast caching) built with modern AI-assisted coding workflows in mind.
- **Framing Note:** Because `2026-12-25_anomalyco-blood-language` already covered the initial GitHub star milestone, this post intentionally shifts angle to the **owner's hands-on impression + video showcase + `v0.0.25` update** while avoiding duplicating `github.com/anomalyco/blood` as a bare repo intro.

## Caveats & Unknowns
- The `0.79 s` vs `1.15 s` One Billion Rows result shown at `t=45s` of the attached video is presented as a project benchmark shown in the video, not an independent CodeHub benchmark.
- No specific code or metrics from the owner's own small test were provided, so the post preserves the owner's brief reaction verbatim without inventing test details.
