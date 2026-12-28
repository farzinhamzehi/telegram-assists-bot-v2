# CodeHub Post-Creation Subagents

Reusable role definitions for CodeHub's 5-specialist post-creation pipeline.

Because Antigravity's `define_subagent` tool registers custom subagent types **per conversation** (they do not survive session recovery or `freshSession: true` scheduled runs), these specs are stored in version control so any orchestrator session can recreate them identically before running a pipeline cycle.

## Roster

> **Mandatory Subagent Model Rule:** Every `invoke_subagent` call for any specialist (`codehub-researcher`, `codehub-writer`, `codehub-editor-rtl`, `codehub-visuals`, `codehub-qa-publisher`, or nested `image-generator`) **MUST** pass `Model: "Gemini Hydrogen (Medium)"` under all conditions — **never** `"inherit"` and never fall back to another model.

| Subagent Name | Role | Write Tools | Subagent Tools | Owns |
| :--- | :--- | :---: | :---: | :--- |
| `codehub-researcher` | Discovery & Research Specialist | Yes | No | `topic-discovery`, `content-planning`, `content-research` |
| `codehub-writer` | Persian Post Writer | Yes | No | `post-writing`, `templates/`, `CHANNEL_GUIDELINES.md` |
| `codehub-editor-rtl` | Persian Humanizer & RTL Formatter | Yes | No | `human-writing`, `persian-rtl-formatting` |
| `codehub-visuals` | Visual Media Producer | Yes | Yes (`image-generator`) | `visual-production` (and `video-production` planning) |
| `codehub-qa-publisher` | Quality Reviewer & Safe Publisher | Yes | No | `quality-review`, `telegram-approval-publishing` |

## Orchestration Flow (Per Post)

1. Orchestrator runs Step 0 (`python3 scripts/autonomous_ops.py --seed-history && python3 scripts/autonomous_ops.py --check-due`). If exit code `10`, stop immediately. Then run `--acquire-lock`.
2. Define each specialist using `define_subagent` with the exact fields in its `.md` file below (skip any already defined in the current session).
3. Run `codehub-researcher` -> produces verified `research/<slug>.md` and returns candidate metadata.
4. Run `codehub-writer` -> produces `drafts/<slug>/post.html` and `drafts/<slug>/meta.json`.
5. Run in parallel (independent stages on different files, coordinating `meta.json` update in step 6 or sequentially if preferred):
   - `codehub-editor-rtl` edits `drafts/<slug>/post.html` and runs `rtl_format_check.py --normalize`, `lint_human_writing.py`, and `rtl_format_check.py`.
   - `codehub-visuals` creates/collects the required 16:9 image, inspects it with `read_file`, and returns the verified asset path (updating `drafts/<slug>/meta.json` with `media_paths` and `intended_action`, or letting the orchestrator/publisher verify both).
6. Run `codehub-qa-publisher` -> audits facts, Persian human voice, RTL, length cap (`<= 750` chars, or `<= 900` with code), HTML balance, links, and attached image via `read_file`, writes `drafts/<slug>/review.md` (`Status: PASS` or `FAIL`), and if `PASS` in authorized autonomous mode runs `publish_telegram.py --auto-publish drafts/<slug>`.

*Tip: Only one subagent should modify `drafts/<slug>/meta.json` at a time (`codehub-writer` creates it; `codehub-visuals` updates `media_paths`/`intended_action`).*
