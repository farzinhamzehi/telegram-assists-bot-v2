#!/usr/bin/env python3
"""Persian RTL, Telegram hashtag safety, orthography, & Unicode BiDi validator/normalizer."""

from __future__ import annotations

import argparse
import html
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
import codehub_schema  # noqa: E402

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
AMBIGUOUS_LTR_TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9\u2066\u2068/.])"
    r"(?:C\+\+|C#|\.[A-Za-z][A-Za-z0-9.+-]*|[A-Za-z][A-Za-z0-9]*(?:[-.][A-Za-z0-9]+)+)"
    r"(?![A-Za-z0-9.\u2069])"
)

HTML_TOKEN_RE = re.compile(r"(<[^>]+>)")
PROTECTED_SPAN_RE = re.compile(r"(https?://[^\s<>\"']+|#[A-Za-z0-9_\u0600-\u06ff\u200c]+)")
ARABIC_CHARS_MAP = str.maketrans({"ي": "ی", "ك": "ک", "ة": "ه"})
MISSING_ZWNJ_MI_RE = re.compile(r"(?<![\u0600-\u06ff\u200c])(ن?می) +([\u0600-\u06ff]{2,})")
SPACE_BEFORE_PUNCT_RE = re.compile(r"([\u0600-\u06ff]) +([،؛؟!]|\.(?!\.))")
ASCII_COMMA_BETWEEN_FA_RE = re.compile(r"([\u0600-\u06ff\u06f0-\u06f9]) *, *([\u0600-\u06ff\u06f0-\u06f9])")
PERSIAN_THOUSANDS_ASCII_COMMA_RE = re.compile(r"([\u06f0-\u06f9]),([\u06f0-\u06f9]{3})(?![\u06f0-\u06f9])")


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
    for m in re.finditer(r'href="([^"]*)"', raw_html):
        if any(c in ALL_BIDI_CHARS for c in m.group(1)):
            issues.append(f"Invisible BiDi character inside URL href: {m.group(1)!r}")
    for m in re.finditer(r"https?://[^\s<>\"']+", raw_html):
        if any(c in ALL_BIDI_CHARS for c in m.group(0)):
            issues.append(f"Invisible BiDi character inside bare URL: {m.group(0)!r}")
    for m in re.finditer(r"#[^\s<>]+", strip_html(raw_html)):
        if any(c in ALL_BIDI_CHARS for c in m.group(0)):
            issues.append(f"Invisible BiDi character inside hashtag: {m.group(0)!r}")
    for m in re.finditer(r"<(code|pre)(?:\s[^>]*)?>(.*?)</\1>", raw_html, re.S):
        if any(c in ALL_BIDI_CHARS for c in m.group(2)):
            issues.append(f"Invisible BiDi character inside <{m.group(1)}> block.")
    return issues


def check_hashtags(raw_html: str) -> list[str]:
    """Check Telegram hashtag compatibility (no U+200C ZWNJ!) and canonical spelling."""
    issues: list[str] = []
    tags = codehub_schema.extract_hashtags(raw_html)
    for tag in tags:
        if "\u200c" in tag:
            suggested = codehub_schema.normalize_hashtag_token(tag)
            issues.append(
                f"Hashtag '#{tag}' contains ZWNJ (U+200C), which breaks Telegram clickable hashtags. Use '#{suggested}'."
            )
            continue
        canonical = codehub_schema.normalize_hashtag_token(tag)
        if canonical != tag:
            issues.append(
                f"Non-canonical hashtag '#{tag}' detected; normalize to '#{canonical}'."
            )
    return issues


def _mask_protected_inline(raw_line: str) -> str:
    """Replace href URLs, bare URLs, and <code>...</code> inner text with neutral Latin placeholders."""
    line = re.sub(r'href="[^"]*"', "", raw_line)
    line = re.sub(r"<code(?:\s[^>]*)?>.*?</code>", "CODE", line, flags=re.S)
    line = re.sub(r"https?://\S+", "URL", line)
    return strip_html(line)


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

    # 4. Telegram-safe & canonical hashtags (NO ZWNJ inside hashtags!)
    issues.extend(check_hashtags(raw_html))

    # Mask <pre>...</pre> blocks before line-by-line Persian checks
    no_pre = re.sub(r"<pre(?:\s[^>]*)?>.*?</pre>", "", raw_html, flags=re.S)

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

        # 5. Paragraph base direction (first strong character must be RTL)
        direction, ch = first_strong_bidi(plain)
        if direction == "L":
            lead_word = LATIN_WORD_RE.search(plain)
            sample = lead_word.group(0) if lead_word else ch
            issues.append(
                f"Line {line_no}: Persian paragraph starts with English ({sample!r}), forcing LTR base direction. Introduce it in Persian first (e.g., 'شرکت {sample}' / 'مدل {sample}')."
            )

        # 6. Mid-paragraph sentences starting with English after Persian sentence end
        for sent_m in re.finditer(r"(?:[\.؟!]\s+)([A-Za-z][A-Za-z0-9_.-]*)", plain):
            prefix = plain[max(0, sent_m.start() - 12) : sent_m.start()]
            # Exempt only genuine abbreviations/versions/decimals (e.g. Next.js, v1.2, 3.5)
            # NOT sentences ending with a standalone year or number like '2026. OpenAI'
            if re.search(r"(?:\b(?:Dr|Mr|Ms|vs|e\.g|i\.e|No|St)|\d+\.\d+|[A-Za-z])$", prefix):
                continue
            word = sent_m.group(1)
            issues.append(
                f"Line {line_no}: Persian sentence begins with English word {word!r}. Introduce it naturally with a Persian word first."
            )

        # 7. Balanced parentheses & brackets on line
        if plain.count("(") != plain.count(")"):
            issues.append(f"Line {line_no}: Unbalanced parentheses '(' / ')'.")
        if plain.count("[") != plain.count("]"):
            issues.append(f"Line {line_no}: Unbalanced square brackets '[' / ']'.")
        if plain.count("«") != plain.count("»"):
            issues.append(f"Line {line_no}: Unbalanced Persian guillemets '«' / '»'.")

        # 8. Orthography & punctuation inside Persian prose (excluding URLs & <code>)
        prose = _mask_protected_inline(raw_line)
        if re.search(r"[\u0600-\u06ff]\s*\?", prose):
            issues.append(f"Line {line_no}: ASCII '?' used in Persian text; use Persian '؟'.")
        if any(c in prose for c in ("ي", "ك", "ة")):
            issues.append(f"Line {line_no}: Arabic keyboard letter (ي/ك/ة) used in Persian text; use ی/ک/ه.")
        m_comma = ASCII_COMMA_BETWEEN_FA_RE.search(prose)
        if m_comma:
            issues.append(
                f"Line {line_no}: ASCII ',' inside Persian text ({m_comma.group(0)!r}); use '٬' for thousands or '،' between clauses."
            )
        m_space_p = SPACE_BEFORE_PUNCT_RE.search(prose)
        if m_space_p:
            issues.append(
                f"Line {line_no}: Extra space before Persian punctuation ({m_space_p.group(0)!r})."
            )
        m_mi = MISSING_ZWNJ_MI_RE.search(prose)
        if m_mi:
            issues.append(
                f"Line {line_no}: Missing ZWNJ (نیم‌فاصله) in '{m_mi.group(1)} {m_mi.group(2)}'; write '{m_mi.group(1)}\u200c{m_mi.group(2)}'."
            )

        # 9. Excessive invisible BiDi marks
        bidi_count = sum(1 for c in raw_line if c in (LRI, RLI, FSI, PDI))
        if bidi_count > 12:
            issues.append(
                f"Line {line_no}: Excessive directional isolate marks ({bidi_count}); apply only where needed."
            )

    return issues


def _normalize_text_segment(seg: str) -> str:
    """Normalize a non-HTML text segment while keeping embedded URLs and hashtags untouched by LRI/PDI."""
    parts = PROTECTED_SPAN_RE.split(seg)
    out: list[str] = []
    for part in parts:
        if not part:
            continue
        if part.startswith(("http://", "https://")):
            out.append(part)
        elif part.startswith("#"):
            # Telegram-safe hashtag normalization (ZWNJ -> '_' + canonical spelling)
            canon = codehub_schema.normalize_hashtag_token(part[1:])
            out.append(f"#{canon}")
        else:
            s = part.translate(ARABIC_CHARS_MAP)
            s = PERSIAN_THOUSANDS_ASCII_COMMA_RE.sub(r"\1٬\2", s)
            s = SPACE_BEFORE_PUNCT_RE.sub(r"\1\2", s)
            s = MISSING_ZWNJ_MI_RE.sub(lambda m: f"{m.group(1)}\u200c{m.group(2)}", s)
            s = AMBIGUOUS_LTR_TOKEN_RE.sub(lambda m: f"{LRI}{m.group(0)}{PDI}", s)
            out.append(s)
    return "".join(out)


def normalize_rtl(raw_html: str) -> str:
    """Safely normalize BiDi isolates, hashtags (no ZWNJ), Arabic letters, and Persian punctuation."""
    cleaned = raw_html
    for ch in set(FORBIDDEN_BIDI) | {LRI, PDI}:
        cleaned = cleaned.replace(ch, "")

    out_lines: list[str] = []
    in_pre = False
    for line in cleaned.splitlines():
        if re.search(r"<pre(?:\s[^>]*)?>", line):
            in_pre = True
        if in_pre:
            out_lines.append(line)
            if "</pre>" in line:
                in_pre = False
            continue

        plain = strip_html(line).strip()
        if not plain or is_footer_line(plain):
            out_lines.append(line)
            continue

        if is_hashtag_line(plain):
            norm_tags = [
                f"#{codehub_schema.normalize_hashtag_token(t[1:])}"
                for t in plain.split()
            ]
            # Move Persian hashtags before English hashtags while preserving relative order
            fa_tags = [t for t in norm_tags if PERSIAN_CHAR_RE.search(t)]
            en_tags = [t for t in norm_tags if not PERSIAN_CHAR_RE.search(t)]
            ordered = list(dict.fromkeys(fa_tags + en_tags))
            out_lines.append(" ".join(ordered))
            continue

        if not PERSIAN_CHAR_RE.search(plain):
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
            new_parts.append(_normalize_text_segment(part))
        out_lines.append("".join(new_parts))

    return "\n".join(out_lines) + ("\n" if raw_html.endswith("\n") else "")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate/normalize Persian RTL formatting for Telegram HTML.")
    parser.add_argument("path", type=Path, help="Path to post.html or draft directory")
    parser.add_argument("--normalize", action="store_true", help="Apply safe normalization in place before validating")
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
            print(f"NORMALIZED ({target}): Applied targeted RTL, hashtag, and orthography normalization.")

    issues = validate_rtl(raw)
    if issues:
        print(f"FAIL ({target}):", file=sys.stderr)
        for item in issues:
            print(f"  - {item}", file=sys.stderr)
        return 1

    print(f"PASS ({target}): Persian RTL directionality, hashtag safety, and BiDi hygiene verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
