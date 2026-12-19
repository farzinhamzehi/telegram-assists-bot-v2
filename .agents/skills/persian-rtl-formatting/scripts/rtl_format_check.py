#!/usr/bin/env python3
"""Persian RTL & Unicode Bidirectional validator/normalizer for CodeHub Telegram HTML."""

from __future__ import annotations

import argparse
import html
import re
import sys
import unicodedata
from pathlib import Path

LRI = "\u2066"
RLI = "\u2067"
FSI = "\u2068"
PDI = "\u2069"

FORBIDDEN_BIDI = {
    "\u202a": "LRE (U+202A)",
    "\u202b": "RLE (U+202B)",
    "\u202c": "PDF (U+202C)",
    "\u202d": "LRO (U+202D)",
    "\u202e": "RLO (U+202E)",
}

ALL_BIDI_CHARS = set(FORBIDDEN_BIDI) | {LRI, RLI, FSI, PDI, "\u200e", "\u200f"}

PERSIAN_CHAR_RE = re.compile(r"[\u0600-\u06ff]")
LATIN_WORD_RE = re.compile(r"[A-Za-z][A-Za-z0-9_.+-]*")

# Tokens with internal/trailing symbols that often misorder in RTL
# Must capture FULL version/dotted tokens (e.g. GPT-Live-1.2, GPT-6.3, Claude-3.5-Sonnet, Next.js, C++, C#, .NET, CVE-2026-126187)
AMBIGUOUS_LTR_TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9\u2066\u2068/.])"
    r"(?:C\+\+|C#|\.[A-Za-z][A-Za-z0-9.+-]*|[A-Za-z][A-Za-z0-9]*(?:[-.][A-Za-z0-9]+)+)"
    r"(?![A-Za-z0-9.\u2069])"
)

HTML_TOKEN_RE = re.compile(r"(<[^>]+>)")


def first_strong_bidi(text: str) -> tuple[str | None, str]:
    """Return ('L' | 'R', char) for the first strong BiDi character in text."""
    for ch in text:
        bc = unicodedata.bidirectional(ch)
        if bc == "L":
            return "L", ch
        if bc in ("R", "AL"):
            return "R", ch
    return None, ""


def strip_html(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def is_footer_line(plain_line: str) -> bool:
    s = plain_line.strip()
    return "codehub" in s.lower() or "@codeeehub" in s.lower()


def is_hashtag_line(plain_line: str) -> bool:
    tokens = plain_line.strip().split()
    return bool(tokens) and all(t.startswith("#") for t in tokens)


def check_balanced_isolates(text: str) -> list[str]:
    issues: list[str] = []
    depth = 0
    for idx, ch in enumerate(text):
        if ch in (LRI, RLI, FSI):
            depth += 1
        elif ch == PDI:
            depth -= 1
            if depth < 0:
                issues.append(f"Unmatched PDI (U+2069) at offset {idx}.")
                depth = 0
    if depth != 0:
        issues.append(f"Unclosed Unicode directional isolate(s): {depth} missing PDI (U+2069).")
    return issues


def check_protected_spans(raw_html: str) -> list[str]:
    issues: list[str] = []
    # Check href URLs
    for m in re.finditer(r'href="([^"]*)"', raw_html):
        if any(c in ALL_BIDI_CHARS for c in m.group(1)):
            issues.append(f"Invisible BiDi character inside URL href: {m.group(1)!r}")
    # Check bare URLs
    for m in re.finditer(r"https?://[^\s<>\"']+", raw_html):
        if any(c in ALL_BIDI_CHARS for c in m.group(0)):
            issues.append(f"Invisible BiDi character inside bare URL: {m.group(0)!r}")
    # Check hashtags
    for m in re.finditer(r"#[^\s<>]+", strip_html(raw_html)):
        if any(c in ALL_BIDI_CHARS for c in m.group(0)):
            issues.append(f"Invisible BiDi character inside hashtag: {m.group(0)!r}")
    # Check code/pre blocks
    for m in re.finditer(r"<(code|pre)>(.*?)</\1>", raw_html, re.S):
        if any(c in ALL_BIDI_CHARS for c in m.group(2)):
            issues.append(f"Invisible BiDi character inside <{m.group(1)}> block.")
    return issues


def validate_rtl(raw_html: str) -> list[str]:
    issues: list[str] = []

    # 1. Forbidden BiDi overrides
    for ch, name in FORBIDDEN_BIDI.items():
        if ch in raw_html:
            issues.append(f"Forbidden BiDi override character detected: {name}.")

    # 2. Balanced Unicode isolates & split-token check
    issues.extend(check_balanced_isolates(raw_html))
    if re.search(r"\u2069\.[A-Za-z0-9]|[A-Za-z0-9]\.\u2066", raw_html):
        issues.append("BiDi isolate splits a dotted version/identifier (e.g. '1\\u2069.2').")

    # 3. Protected spans (URLs, hashtags, code/pre)
    issues.extend(check_protected_spans(raw_html))

    # Mask <pre>...</pre> blocks before line-by-line Persian checks
    no_pre = re.sub(r"<pre>.*?</pre>", "", raw_html, flags=re.S)

    for line_no, raw_line in enumerate(no_pre.splitlines(), 1):
        plain = strip_html(raw_line).strip()
        if not plain or is_footer_line(plain):
            continue

        # Hashtag line check
        if is_hashtag_line(plain):
            tags = plain.split()
            has_persian_tag = any(PERSIAN_CHAR_RE.search(t) for t in tags)
            if has_persian_tag and not PERSIAN_CHAR_RE.search(tags[0]):
                issues.append(
                    f"Line {line_no}: Hashtag line starts with English tag ({tags[0]}) before Persian tags; put a Persian hashtag first to preserve RTL."
                )
            continue

        # Only check lines that contain Persian text
        if not PERSIAN_CHAR_RE.search(plain):
            continue

        # 4. Paragraph base direction (first strong character must be RTL)
        direction, ch = first_strong_bidi(plain)
        if direction == "L":
            lead_word = LATIN_WORD_RE.search(plain)
            sample = lead_word.group(0) if lead_word else ch
            issues.append(
                f"Line {line_no}: Persian paragraph starts with English ({sample!r}), forcing LTR base direction. Introduce it in Persian first (e.g., 'شرکت {sample}' / 'مدل {sample}')."
            )

        # 5. Mid-paragraph sentences starting with English after Persian sentence end
        for sent_m in re.finditer(r"(?:[\.؟!]\s+)([A-Za-z][A-Za-z0-9_.-]*)", plain):
            # Ignore if preceded by a URL or domain or abbreviation like Next.js
            prefix = plain[max(0, sent_m.start() - 12) : sent_m.start()]
            if re.search(r"[A-Za-z0-9]$", prefix):
                continue
            word = sent_m.group(1)
            issues.append(
                f"Line {line_no}: Persian sentence begins with English word {word!r}. Introduce it naturally with a Persian word first."
            )

        # 6. Balanced parentheses & brackets on line
        if plain.count("(") != plain.count(")"):
            issues.append(f"Line {line_no}: Unbalanced parentheses '(' / ')'.")
        if plain.count("[") != plain.count("]"):
            issues.append(f"Line {line_no}: Unbalanced square brackets '[' / ']'.")
        if plain.count("«") != plain.count("»"):
            issues.append(f"Line {line_no}: Unbalanced Persian guillemets '«' / '»'.")

        # 7. ASCII question mark directly after Persian word
        if re.search(r"[\u0600-\u06ff]\s*\?", plain):
            issues.append(
                f"Line {line_no}: ASCII '?' used in Persian text; use Persian '؟'."
            )

        # 8. Excessive invisible BiDi marks (> 8 isolates per line signals blind insertion)
        bidi_count = sum(1 for c in raw_line if c in (LRI, RLI, FSI, PDI))
        if bidi_count > 12:
            issues.append(
                f"Line {line_no}: Excessive directional isolate marks ({bidi_count}); apply only where needed."
            )

    return issues


def normalize_rtl(raw_html: str) -> str:
    """Safely isolate ambiguous LTR-with-punctuation tokens using LRI/PDI outside tags/URLs/code/hashtags."""
    # Remove forbidden overrides and existing LRI/PDI isolates before clean re-isolation
    cleaned = raw_html
    for ch in set(FORBIDDEN_BIDI) | {LRI, PDI}:
        cleaned = cleaned.replace(ch, "")

    out_lines: list[str] = []
    in_pre = False
    for line in cleaned.splitlines():
        if "<pre>" in line:
            in_pre = True
        if in_pre:
            out_lines.append(line)
            if "</pre>" in line:
                in_pre = False
            continue

        plain = strip_html(line).strip()
        if not plain or is_footer_line(plain) or is_hashtag_line(plain) or not PERSIAN_CHAR_RE.search(plain):
            out_lines.append(line)
            continue

        parts = HTML_TOKEN_RE.split(line)
        in_protected_tag = False
        new_parts: list[str] = []
        for part in parts:
            if not part:
                continue
            if part.startswith("<") and part.endswith(">"):
                low = part.lower()
                if low.startswith(("<code", "<pre", "<a ")):
                    in_protected_tag = True
                elif low.startswith(("</code", "</pre", "</a")):
                    in_protected_tag = False
                new_parts.append(part)
                continue
            if in_protected_tag:
                new_parts.append(part)
                continue
            # Wrap ambiguous LTR-with-punctuation tokens if not already isolated and not part of URL/hashtag
            def _wrap(m: re.Match[str]) -> str:
                tok = m.group(0)
                return f"{LRI}{tok}{PDI}"

            # Skip segments containing http:// or https:// or #
            if "http://" in part or "https://" in part or "#" in part:
                new_parts.append(part)
            else:
                new_parts.append(AMBIGUOUS_LTR_TOKEN_RE.sub(_wrap, part))
        out_lines.append("".join(new_parts))

    return "\n".join(out_lines) + ("\n" if raw_html.endswith("\n") else "")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate/normalize Persian RTL formatting for Telegram HTML.")
    parser.add_argument("path", type=Path, help="Path to post.html or draft directory")
    parser.add_argument("--normalize", action="store_true", help="Apply safe LRI/PDI isolation in place before validating")
    args = parser.parse_args()

    target = args.path / "post.html" if args.path.is_dir() else args.path
    if not target.exists():
        print(f"ERROR: File not found: {target}", file=sys.stderr)
        return 2

    raw = target.read_text(encoding="utf-8")
    if args.normalize:
        normalized = normalize_rtl(raw)
        if normalized != raw:
            target.write_text(normalized, encoding="utf-8")
            raw = normalized
            print(f"NORMALIZED ({target}): Applied targeted LRI/PDI isolation.")

    issues = validate_rtl(raw)
    if issues:
        print(f"FAIL ({target}):", file=sys.stderr)
        for item in issues:
            print(f"  - {item}", file=sys.stderr)
        return 1

    print(f"PASS ({target}): Persian RTL directionality and BiDi hygiene verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
