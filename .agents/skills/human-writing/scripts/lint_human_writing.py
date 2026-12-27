#!/usr/bin/env python3
"""Deterministic Persian AI-pattern & style linter for CodeHub drafts."""

from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

BANNED_PHRASES = [
    "در دنیای امروز",
    "امروزه با پیشرفت",
    "در عصر حاضر",
    "در این مقاله قصد داریم",
    "در این پست قصد داریم",
    "بیایید نگاهی بیندازیم",
    "نکته قابل توجه این است که",
    "شایان ذکر است که",
    "در نهایت می‌توان گفت",
    "به طور خلاصه می‌توان نتیجه گرفت",
    "امیدوارم این مطلب برای شما مفید باشد",
    "امیدوارم براتون مفید باشه",
    "به ارمغان می‌آورد",
    "مورد بهره‌برداری قرار می‌گیرد",
    # Narrated candor / fake authenticity
    "بذارید روراست باشم",
    "صادقانه بخوام بگم",
    "حقیقتش اینه که",
    # Generic share-post framing
    "این پست رو حتماً سیو کنید",
    "این پست رو حتما سیو کنید",
    "اگر این مطلب براتون جالب بود",
    # Trailing hype / vague grandiosity
    "تحولی عظیم در",
    "گامی بزرگ در جهت",
    "آینده را متحول می‌کند",
]

AD_COPY_PATTERNS = [
    re.compile(r"اگر\s+از\s+.{3,80}\s+خسته\s+شدید"),
    re.compile(r"چرا\s+خیلی\s+از\s+تیم‌ها\s+به\s+.{2,40}\s+مهاجرت"),
    re.compile(r"بهترین\s+ابزار\s+دنیا|انقلابی‌ترین|صددرصد\s+تضمینی"),
    re.compile(r"فقط\s+یک\s+.{2,40}\s+نیست[؛;،,]\s*(?:یک\s+)?(?:انقلاب|تحول|دگرگونی)"),
]

# Common decorative emojis used as AI bullet/line prefixes (excluding footer 🔴)
DECORATIVE_PREFIX_RE = re.compile(
    r"^\s*[✅🔹🔸🔘⚡🔧📦🐍💡⚙📊🌐🔗👉🚀🧠📱🕸]", re.MULTILINE
)
BOLD_EMOJI_BULLET_RE = re.compile(
    r"^\s*[✅🔹🔸🔘⚡🚀]\s*<b>[^<]{2,60}:?</b>", re.MULTILINE
)


PLACEHOLDER_PATTERNS = [
    re.compile(r"\b(?:TODO|TBD|FIXME)\b"),
    re.compile(r"\[NEEDS VERIFICATION[^\]]*\]", re.IGNORECASE),
    re.compile(r"\{\{[^}]+\}\}"),
    re.compile(r"lorem ipsum", re.IGNORECASE),
]


def _normalize_match_text(s: str) -> str:
    s = s.replace("ي", "ی").replace("ك", "ک").replace("ة", "ه")
    return re.sub(r"[\u200c\s]+", "", s)


def strip_footer(text: str) -> str:
    lines = text.strip().splitlines()
    while lines and (
        "codeeehub" in lines[-1]
        or lines[-1].strip().startswith("#")
        or not lines[-1].strip()
    ):
        lines.pop()
    return "\n".join(lines)


def lint_text(raw_html: str) -> list[str]:
    issues: list[str] = []
    body_html = strip_footer(raw_html)
    body_plain = html.unescape(re.sub(r"<[^>]+>", "", body_html))
    body_norm = _normalize_match_text(body_plain)

    for phrase in BANNED_PHRASES:
        if _normalize_match_text(phrase) in body_norm:
            issues.append(f"Banned AI cliché detected: {phrase!r}")

    for pat in AD_COPY_PATTERNS:
        m = pat.search(body_plain)
        if m:
            issues.append(f"Promotional / ad-copy hook detected: {m.group(0)!r}")

    for pat in PLACEHOLDER_PATTERNS:
        m = pat.search(body_plain)
        if m:
            issues.append(f"Unresolved placeholder/draft artifact detected: {m.group(0)!r}")

    bold_bullets = BOLD_EMOJI_BULLET_RE.findall(body_html)
    if len(bold_bullets) >= 3:
        issues.append(
            f"Repetitive AI emoji+bold-label bullet pattern detected ({len(bold_bullets)} lines)."
        )

    deco_lines = DECORATIVE_PREFIX_RE.findall(body_plain)
    if len(deco_lines) >= 3:
        issues.append(
            f"Excessive decorative emoji line prefixes in body ({len(deco_lines)} lines; keep <= 2)."
        )

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint a CodeHub draft for AI patterns.")
    parser.add_argument("path", type=Path, help="Path to post.html or draft directory")
    args = parser.parse_args()

    target = args.path / "post.html" if args.path.is_dir() else args.path
    if not target.exists():
        print(f"ERROR: File not found: {target}", file=sys.stderr)
        return 2

    issues = lint_text(target.read_text(encoding="utf-8"))
    if issues:
        print(f"FAIL ({target}):", file=sys.stderr)
        for item in issues:
            print(f"  - {item}", file=sys.stderr)
        return 1

    print(f"PASS ({target}): No banned AI clichés or repetitive scaffolds detected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
