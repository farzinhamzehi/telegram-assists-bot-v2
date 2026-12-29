# CodeHub Topic Radar (`research/topic_radar.md`)

- **Eligible Ranked Stories:** 3
- **Filtered / Held Back (Low-Value, Stale, or Unverified):** 0
- **Duplicates Merged:** 0

## Ranked Editorial Candidates

### 1. SK hynix Starts Early Mass Production of 8-High 32GB HBM4E AI Memory (Priority: 5.0/5.0)
- **Category:** Hardware & Computing | **Target Audience:** `Beginner` | **Format:** Technical Explainer
- **Dates:** Published `2026-12-27` | Discovered `2026-12-29`
- **Scores:** Importance `5/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** SK hynix announced on December 27, 2026 that it completed development and began early mass production of 8-High 32GB HBM4E high-bandwidth memory for AI accelerators, delivering over 16 Gbps per pin and more than 20% better power efficiency than HBM4.
- **Why It Matters:** High-bandwidth memory is one of the tightest bottlenecks in AI chip scaling; pulling 8-layer HBM4E production forward lets chipmakers qualify next-generation AI accelerators earlier while stretching scarce DRAM wafers further than 12-layer stacks.
- **Editorial Angle:** Explain in accessible terms what HBM memory is inside AI chips, what SK hynix achieved with 8-High 32GB HBM4E (16+ Gbps/pin, >20% lower power), why shifting from 12-layer to 8-layer helps stretch supply, and note analyst caveats that initial output is for customer qualification.
- **Sources:** https://news.skhynix.com/en/mass-production-hbm4e/, https://www.tomshardware.com/pc-components/dram/sk-hynix-starts-hbm4e-mass-production-months-ahead-of-samsungs-reported-march-target-32gb-stacks-use-eight-dram-dies-instead-of-12-as-ai-chipmakers-chase-supply, https://thenextweb.com/news/sk-hynix-hbm4e-mass-production-8-layer

### 2. AWS Launches Amazon Bedrock Managed Agents for OpenAI in Preview (Priority: 4.45/5.0)
- **Category:** Technology Companies & Industry | **Target Audience:** `Intermediate` | **Format:** Industry Analysis
- **Dates:** Published `2026-12-28` | Discovered `2026-12-29`
- **Scores:** Importance `4/5`, Recency `5/5`, Credibility `Confirmed`
- **Summary:** AWS introduced Amazon Bedrock Managed Agents for OpenAI in preview on December 28, 2026, running OpenAI's Codex agent harness natively on Bedrock with durable multi-day sessions, context compaction, and AWS IAM / SigV4 authentication.
- **Why It Matters:** Enterprises no longer have to manage separate OpenAI API keys or self-host long-running agent loops; AWS is embedding OpenAI's agent runtime directly into its cloud governance and IAM perimeter.
- **Editorial Angle:** Break down the split execution architecture (model inference and state on Bedrock, tool/code execution in customer-controlled compute) and what IAM-authenticated OpenAI agents mean for enterprise cloud adoption.
- **Sources:** https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview/

### 3. AMD Demonstrates 763B DeepSeek V4.1 Flash Running Locally on Ryzen AI Max PRO 400 Agentic PCs (Priority: 4.15/5.0)
- **Category:** Hardware & Computing | **Target Audience:** `Advanced` | **Format:** Technical Explainer
- **Dates:** Published `2026-12-21` | Discovered `2026-12-29`
- **Scores:** Importance `4/5`, Recency `4/5`, Credibility `Confirmed`
- **Summary:** AMD showed DeepSeek V4.1 Flash (763B total parameters) running locally on a single Ryzen AI Max PRO 400 workstation with 192GB unified memory by offloading its 196B Engram lookup table to an NVMe SSD.
- **Why It Matters:** Demonstrates how unified memory plus NVMe offloading can bring frontier-scale Mixture-of-Experts models with 256K context onto desktop workstations without multi-GPU server racks.
- **Editorial Angle:** Explain the architecture trick behind running a 763B MoE + Engram model on a single client APU using dynamic 2-bit quantization and deterministic NVMe SSD lookups.
- **Sources:** https://www.amd.com/en/blogs/2026/run-deepseek-v4-1-flash-ryzen-ai-max-pro-400-agentic-pcs.html
