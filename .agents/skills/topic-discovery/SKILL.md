---
name: topic-discovery
description: >-
  Use this skill to proactively monitor and discover important technology, AI,
  big-tech company, software, hardware, cybersecurity, and emerging-science
  developments, deduplicate stories, score and rank them in research/topic_queue.json
  and research/topic_radar.md before content-planning.
---

# Topic Discovery & Ranking (`topic-discovery`)

CodeHub does not wait for manual topic prompts and does not cover random GitHub repos or generic tools. Use this skill to continuously find, evaluate, deduplicate, and rank high-impact technology and AI developments.

## 1. Multi-Source Discovery Sweep
Run focused `search_web` queries across multiple reliable source types (never rely on a single source):
- **AI Labs & Models:** OpenAI, Google DeepMind, Anthropic, Meta AI, xAI, Microsoft AI blogs & releases.
- **Tech Companies & Industry:** Google, Apple, Microsoft, NVIDIA, Amazon, Meta, Tesla announcements, acquisitions, partnerships, strategic shifts.
- **Software & Cloud Ecosystems:** Major language, runtime, framework, and cloud releases.
- **Hardware & Computing:** NVIDIA, AMD, Intel, Apple Silicon, AI chips, data centers, robotics.
- **Cybersecurity & Privacy:** Major incidents, critical CVEs/patches, breaches, security research.
- **Science & Internet Industry:** Quantum, space, biotech+AI, browsers, search, major platform shifts.
- **Trending / Most-Starred GitHub Repositories:** Actively check GitHub Trending / high-velocity starred open-source repos (via live GitHub API or `trendshift.io` / `star-history.com`), verify live star counts and active maintenance, and cover standout projects with crisp short posts.

## 2. Candidate Record Schema (All 13 Fields Required)
Record discovered candidates in `research/topic_candidates.json` with:
- `topic_title`
- `category`
- `discovery_date` (`YYYY-MM-DD`)
- `original_publication_date` (`YYYY-MM-DD` or verified date string)
- `source_links` (list of canonical URLs)
- `short_explanation`
- `why_it_matters`
- `importance_score` (`1–5`)
- `recency_score` (`1–5`)
- `credibility_status` (`Confirmed` | `Reported` | `Rumored` | `Speculative`)
- `recommended_format` (e.g., `Breaking Tech News`, `Industry Analysis`, `Security Alert`, `Technical Explainer`)
- `target_audience` (`Beginner` | `Intermediate` | `Advanced` | `General technology audience`)
- `suggested_editorial_angle`

## 3. Deduplicate, Filter & Rank
Run:
`python3 .agents/skills/topic-discovery/scripts/rank_topics.py --input research/topic_candidates.json`

The script:
1. Merges duplicate/overlapping stories (matching URLs, `dedupe_key`, or high title similarity) into a single grouped topic with combined `source_links`.
2. Filters out low-value noise (`importance_score < 3`, random repo/tool promos) and flags `Rumored`/`Speculative` items as non-publishable until verified.
3. Ranks remaining candidates by composite priority (`Importance`, `Recency`, `Credibility`) and writes `research/topic_queue.json` and `research/topic_radar.md`.

## 4. Hand Off
Pass the top-ranked verified candidate(s) from `research/topic_radar.md` to `content-planning` and `content-research`.
