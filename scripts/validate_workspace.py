#!/usr/bin/env python3
"""Validate CodeHub workspace structure, Antigravity compatibility, and templates."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "AGENTS.md",
    "CHANNEL_GUIDELINES.md",
    "EDITORIAL_MIX.md",
    "APPROVAL_POLICY.md",
    "README.md",
    "analysis/CHANNEL_ANALYSIS.md",
    "templates/README.md",
    ".agents/skills/human-writing/scripts/lint_human_writing.py",
    ".agents/skills/persian-rtl-formatting/scripts/rtl_format_check.py",
    ".agents/skills/topic-discovery/scripts/rank_topics.py",
    "config/autonomous_config.json",
    "scripts/autonomous_ops.py",
    "scripts/codehub_daemon.py",
]

REQUIRED_SKILLS = [
    "autonomous-pipeline",
    "topic-discovery",
    "content-planning",
    "content-research",
    "post-writing",
    "human-writing",
    "persian-rtl-formatting",
    "visual-production",
    "video-production",
    "quality-review",
    "telegram-approval-publishing",
]

REQUIRED_DIRS = [
    "drafts",
    "approved",
    "published",
    "media/source",
    "media/generated",
    "research",
    "logs",
    "config",
    "state",
]


def main() -> int:
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        p = ROOT / rel
        if not p.exists():
            errors.append(f"Missing required file: {rel}")

    agents_md = ROOT / "AGENTS.md"
    if agents_md.exists():
        size = agents_md.stat().st_size
        if size > 24000:
            errors.append(f"AGENTS.md exceeds Antigravity 24,000 byte limit ({size} bytes)")

    for d in REQUIRED_DIRS:
        if not (ROOT / d).is_dir():
            errors.append(f"Missing required directory: {d}")

    templates = sorted((ROOT / "templates").glob("[0-9][0-9]-*.md"))
    if len(templates) < 13:
        errors.append(f"Expected >= 13 numbered templates, found {len(templates)}")

    for skill in REQUIRED_SKILLS:
        sfile = ROOT / ".agents" / "skills" / skill / "SKILL.md"
        if not sfile.exists():
            errors.append(f"Missing skill: {sfile}")
            continue
        text = sfile.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            errors.append(f"Skill missing YAML frontmatter: {sfile}")
            continue
        fm = m.group(1)
        if f"name: {skill}" not in fm:
            errors.append(f"Skill frontmatter name mismatch in {sfile}")
        if "description:" not in fm:
            errors.append(f"Skill frontmatter missing description in {sfile}")

    if not (ROOT / ".git").exists():
        errors.append("Missing .git directory (needed for Antigravity root traversal)")

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1

    print(
        f"PASS: Workspace valid (AGENTS.md={agents_md.stat().st_size}B, "
        f"{len(REQUIRED_SKILLS)} skills, {len(templates)} templates, .git present)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
