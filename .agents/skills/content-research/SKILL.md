---
name: content-research
description: >-
  Use this skill to verify technology and AI news stories from primary sources,
  distinguish publication dates from event dates, verify credibility status
  (Confirmed/Reported/Rumored/Speculative), cross-check multiple sources, and
  separate facts from analysis in research/<slug>.md.
---

# Content Research & Fact-Checking

**Accuracy is more important than speed.** Never publish unverified rumors as confirmed facts.

## Source Priority
1. Official company announcements, blogs, and product release notes
2. Research papers, official GitHub repos, and documentation
3. Reputable technology news publications and major engineering blogs
4. Trusted industry journalists and analysts
5. Developer/social discussions (for discovery only—never sole proof for major claims)

## Steps
1. **Locate Primary Announcement:** Find the original company post, release note, paper, or advisory.
2. **Verify Dates:** Record both the **original publication date** and the **actual event date** (and confirm fast-moving stories are still current).
3. **Cross-Check Claims:** Verify key numbers, capabilities, pricing, or leadership/business statements across at least two reliable sources whenever possible.
4. **Classify Credibility:** Tag the story explicitly as `Confirmed`, `Reported`, `Rumored`, or `Speculative`. If unverified, hold it back—do not present it as confirmed news.
5. **Write Research Notes (`research/<slug>.md`):** Include:
   - Topic, category, target audience, and credibility status
   - Publication date vs event date
   - Verified facts table (`Claim` -> `Primary Source URL` -> `Cross-Check URL`)
   - Technical & business context (**Analysis — separated from Facts**)
   - Explicit caveats, unknowns, or fast-moving developments
