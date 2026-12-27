#!/usr/bin/env python3
"""Validate CodeHub workspace structure, subagents, config, skills, and templates."""

from __future__ import annotations

import json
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
    ".agents/skills/telegram-approval-publishing/scripts/publish_telegram.py",
    ".agents/subagents/README.md",
    "config/autonomous_config.json",
    "scripts/codehub_schema.py",
    "scripts/autonomous_ops.py",
    "scripts/audit_published.py",
    "scripts/codehub_daemon.py",
]

REQUIRED_SUBAGENTS = [
    "codehub-researcher",
    "codehub-writer",
    "codehub-editor-rtl",
    "codehub-visuals",
    "codehub-qa-publisher",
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

    cfg_path = ROOT / "config" / "autonomous_config.json"
    if cfg_path.exists():
        try:
            cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
            for key in (
                "channel_handle",
                "timezone",
                "publish_interval_seconds",
                "min_cooldown_seconds",
                "require_media",
                "max_rendered_chars",
                "max_rendered_chars_with_code",
            ):
                if key not in cfg:
                    errors.append(f"config/autonomous_config.json missing key: {key}")
            if int(cfg.get("min_cooldown_seconds", 0)) > int(cfg.get("publish_interval_seconds", 0)):
                errors.append("min_cooldown_seconds exceeds publish_interval_seconds in config.")
        except ValueError as exc:
            errors.append(f"Invalid JSON in config/autonomous_config.json: {exc}")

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

    for sa in REQUIRED_SUBAGENTS:
        sa_file = ROOT / ".agents" / "subagents" / f"{sa}.md"
        if not sa_file.exists():
            errors.append(f"Missing subagent spec: {sa_file}")
            continue
        text = sa_file.read_text(encoding="utf-8")
        if f"name: {sa}" not in text:
            errors.append(f"Subagent spec frontmatter name mismatch in {sa_file}")

    if not (ROOT / ".git").exists():
        errors.append("Missing .git directory (needed for Antigravity root traversal)")

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1

    print(
        f"PASS: Workspace valid (AGENTS.md={agents_md.stat().st_size}B, "
        f"{len(REQUIRED_SKILLS)} skills, {len(REQUIRED_SUBAGENTS)} subagents, "
        f"{len(templates)} templates, .git present)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
