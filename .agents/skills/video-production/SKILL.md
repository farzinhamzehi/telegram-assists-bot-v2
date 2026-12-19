---
name: video-production
description: >-
  Use this skill to plan short-form developer videos for CodeHub, including
  concepts, Persian narration scripts, scene-by-scene storyboards, on-screen
  captions, editing instructions, and final video quality checks.
---

# Video Production

## Capability Check
Verify whether video-rendering/editing tools (`ffmpeg` or a video-generation tool) are available. Currently, automated video rendering is **not** configured in this workspace—**never pretend a video file was generated**. Deliver production-ready instructions instead.

## Steps
1. **Define Concept & Format:** Choose target duration (`30–90s`) and aspect ratio (`9:16` vertical mobile or `16:9` desktop code walkthrough).
2. **Write Production Package (`drafts/<slug>/video-plan.md`):**
   - **0–3s Hook:** Visual action + spoken Persian hook.
   - **Scene-by-Scene Storyboard Table:** `Scene # | Timecode | Screen/Visual | Spoken Persian Script | On-Screen Caption`.
   - **Editing & Audio Notes:** Cut cadence, font size/contrast for mobile, background music level (if any).
3. **Write Companion Telegram Caption:** Use `post-writing` (`<=1,024` rendered chars) summarizing the takeaway and linking primary sources.
4. **Mandatory Handoff to `human-writing`:** Run the `human-writing` skill on both the spoken Persian narration script in `video-plan.md` and the companion caption before `quality-review` so spoken lines sound natural when read aloud.
5. **Quality Check:** Verify technical accuracy of code/commands shown in the storyboard and ensure limitation disclosure is included in the approval package if `.mp4` is not yet recorded.
