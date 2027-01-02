# CodeHub Topic Radar (`research/topic_radar.md`)

- **Eligible Ranked Stories:** 2
- **Filtered / Held Back (Low-Value, Stale, or Unverified):** 1
- **Duplicates Merged:** 0

## Ranked Editorial Candidates

### 1. RedKnot-MLA: Cross-Prefix Deep-State Reuse Cuts Multi-Agent Coding Inference Costs to $0.025/Task (Priority: 5.0/5.0)
- **Category:** Artificial Intelligence | **Target Audience:** `Advanced` | **Format:** Technical Explainer
- **Dates:** Published `2026-12-29` | Discovered `2027-01-02`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** Xiaohongshu (REDnote AI) published RedKnot-MLA, a non-invasive cross-prefix deep-state reuse runtime for DeepSeek-V4.1-Flash built atop DeepInfer. It decouples prefix-insensitive local sliding-window attention (SWA) KV states from prefix-sensitive global compressed MLA states across multi-agent DAGs.
- **Why It Matters:** Multi-agent coding workflows (OpenCode, Claude Code, Pi Agent, AutoGen) repeatedly process identical source files and tool outputs behind different role prompts, causing standard exact-prefix caching to miss 44%-69% of uncached prefill tokens. RedKnot-MLA cuts average SWE-Pro coding cost to $0.025/task (3.2x cheaper than standard prefix caching and 35x-205x cheaper than frontier commercial APIs) with zero macro accuracy loss (82.0% vs 82.0%).
- **Editorial Angle:** Explain why standard radix/prefix caching breaks in multi-agent DAGs when subagents share codebases under different system prompts, and how RedKnot-MLA's physical decoupling of local SWA vs. global compressed MLA states solves the prefill bottleneck.
- **Sources:** https://arxiv.org/abs/2612.46785, https://github.com/rednote-machine-learning/RedKnot, https://papers.cool/arxiv/2612.46785

### 2. ConfusedTCP (CVE-2026-157840): Critical Linux Kernel IPv4/IPv6 Type-Confusion Vulnerability (Priority: 5.0/5.0)
- **Category:** Cybersecurity & Privacy | **Target Audience:** `Advanced` | **Format:** Security Alert
- **Dates:** Published `2026-12-29` | Discovered `2027-01-02`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** Disclosed Dec 29, 2026, ConfusedTCP (CVE-2026-157840) is a critical type-confusion flaw in the Linux kernel network stack (v3.6 to v7.4) where forged ICMPv4 error packets match dual-stack IPv6 sockets, leading to out-of-bounds reads, kernel panic, or potential RCE.
- **Why It Matters:** Dual-stack IPv4/IPv6 is enabled by default on most cloud servers and containers. Patched in Linux v7.4, v7.3.11, and v6.18.71, with temporary iptables filtering available for unpatched hosts.
- **Editorial Angle:** Break down the ICMPv4-to-IPv6 socket type confusion mechanism, affected kernel range, and immediate patching/iptables mitigation steps.
- **Sources:** https://nvd.nist.gov/vuln/detail/CVE-2026-157840, https://www.cve.org/CVERecord?id=CVE-2026-157840

## Filtered / Held-Back Items

- **OpenAI Legacy API Shutdown: GPT-4o, GPT-4o mini, and GPT-4.1 Retire on January 14, 2027** (Artificial Intelligence, Importance `4/5`, `Confirmed`): *Stale story (80d old as of 2027-01-02; original_publication_date=2026-10-14)*
