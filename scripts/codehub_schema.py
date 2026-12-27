#!/usr/bin/env python3
"""Canonical schema, URL, hashtag, HTML, length, and media helpers for CodeHub.

Single source of truth imported by autonomous_ops.py, publish_telegram.py,
rank_topics.py, rtl_format_check.py, lint_human_writing.py, and audit_published.py.
"""

from __future__ import annotations

import datetime as dt
import html
import re
import struct
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

FOOTER_EXACT = '🔴 <a href="https://t.me/codeeehub">&lt;CodeHub/&gt;</a>'
CHANNEL_URL = "https://t.me/codeeehub"

VALID_CATEGORIES = [
    "Artificial Intelligence",
    "Technology Companies & Industry",
    "Software Development & Programming",
    "Hardware & Computing",
    "Cybersecurity & Privacy",
    "Science & Emerging Technologies",
    "Internet & Digital Industry",
]

TARGET_CATEGORY_SHARES = {
    "Artificial Intelligence": (0.25, 0.30),
    "Technology Companies & Industry": (0.15, 0.20),
    "Software Development & Programming": (0.15, 0.20),
    "Hardware & Computing": (0.10, 0.15),
    "Cybersecurity & Privacy": (0.10, 0.15),
    "Science & Emerging Technologies": (0.05, 0.10),
    "Internet & Digital Industry": (0.05, 0.10),
}

CATEGORY_ALIASES = {
    "ai": "Artificial Intelligence",
    "artificial intelligence": "Artificial Intelligence",
    "ai & machine learning": "Artificial Intelligence",
    "artificial_intelligence": "Artificial Intelligence",
    "technology companies": "Technology Companies & Industry",
    "tech companies": "Technology Companies & Industry",
    "tech-companies": "Technology Companies & Industry",
    "tech_companies": "Technology Companies & Industry",
    "technology companies & industry": "Technology Companies & Industry",
    "industry": "Technology Companies & Industry",
    "tech industry": "Technology Companies & Industry",
    "technology news": "Technology Companies & Industry",
    "technology policy": "Technology Companies & Industry",
    "software": "Software Development & Programming",
    "software development": "Software Development & Programming",
    "software_development": "Software Development & Programming",
    "software development & programming": "Software Development & Programming",
    "software engineering": "Software Development & Programming",
    "open_source_release": "Software Development & Programming",
    "open source": "Software Development & Programming",
    "developer tools": "Software Development & Programming",
    "hardware & computing": "Hardware & Computing",
    "hardware_and_computing": "Hardware & Computing",
    "hardware": "Hardware & Computing",
    "cybersecurity & privacy": "Cybersecurity & Privacy",
    "cybersecurity_privacy": "Cybersecurity & Privacy",
    "cybersecurity": "Cybersecurity & Privacy",
    "security alert": "Cybersecurity & Privacy",
    "security_alert": "Cybersecurity & Privacy",
    "security_advisory": "Cybersecurity & Privacy",
    "science & emerging tech": "Science & Emerging Technologies",
    "science & emerging technologies": "Science & Emerging Technologies",
    "science_and_emerging_tech": "Science & Emerging Technologies",
    "science": "Science & Emerging Technologies",
    "emerging tech": "Science & Emerging Technologies",
    "internet & digital industry": "Internet & Digital Industry",
    "internet_digital_industry": "Internet & Digital Industry",
    "internet": "Internet & Digital Industry",
}

VALID_AUDIENCES = {
    "Beginner",
    "Intermediate",
    "Advanced",
    "General technology audience",
}

VALID_CREDIBILITY = {
    "Confirmed",
    "Reported",
    "Rumored",
    "Speculative",
}

VALID_INTENDED_ACTIONS = {
    "sendPhoto",
    "sendVideo",
    "sendMessage",
    "sendMediaGroup",
}

ALLOWED_SEND_PHOTO_EXTS = {".jpg", ".jpeg", ".png"}
ALLOWED_SEND_VIDEO_EXTS = {".mp4", ".mov", ".m4v"}

SHORTENER_DOMAINS = {
    "bit.ly",
    "tinyurl.com",
    "b2n.ir",
    "t.co",
    "goo.gl",
    "ow.ly",
    "is.gd",
    "buff.ly",
    "rb.gy",
    "yun.ir",
    "tr.im",
    "shorturl.at",
    "rebrand.ly",
    "cutt.ly",
}

REDIRECT_PATTERNS = (
    "vertexaisearch.cloud.google.com/grounding-api-redirect",
    "google.com/url?",
)

TRACKING_QUERY_PARAMS = {
    "fbclid",
    "gclid",
    "igshid",
    "mc_cid",
    "mc_eid",
    "ref",
    "ref_src",
    "s",
    "si",
    "source",
    "spm",
}

# News outlets / platforms where a bare "/" homepage URL is never a valid article source
GENERIC_NEWS_HOMEPAGES = {
    "openai.com",
    "anthropic.com",
    "deepmind.google",
    "blog.google",
    "macrumors.com",
    "decrypt.co",
    "techcrunch.com",
    "theverge.com",
    "theguardian.com",
    "tomshardware.com",
    "zdnet.com",
    "reuters.com",
    "bloomberg.com",
    "wired.com",
    "arstechnica.com",
    "cnet.com",
    "engadget.com",
    "thenextweb.com",
    "mlq.ai",
    "unite.ai",
    "github.com",
    "arxiv.org",
    "nvd.nist.gov",
    "cve.org",
    "cisa.gov",
    "aws.amazon.com",
    "apple.com",
    "microsoft.com",
    "nvidia.com",
    "meta.com",
    "huggingface.co",
    "justice.gov",
    "w3.org",
    "kubernetes.io",
    "news.ycombinator.com",
    "reddit.com",
    "x.com",
    "twitter.com",
    "youtube.com",
}

# Canonical Telegram-safe Persian hashtags (NO U+200C ZWNJ — Telegram breaks hashtag entities on ZWNJ)
CANONICAL_HASHTAG_MAP = {
    "برنامهنویسی": "برنامه_نویسی",
    "برنامه_نویسی": "برنامه_نویسی",
    "توسعهنرمافزار": "توسعه_نرم_افزار",
    "توسعه_نرم_افزار": "توسعه_نرم_افزار",
    "مهندسینرمافزار": "مهندسی_نرم_افزار",
    "مهندسی_نرم_افزار": "مهندسی_نرم_افزار",
    "سختافزار": "سخت_افزار",
    "سخت_افزار": "سخت_افزار",
    "نیمهرسانا": "نیمه_رسانا",
    "نیمه_رسانا": "نیمه_رسانا",
    "آسیبپذیری": "آسیب_پذیری",
    "آسیب_پذیری": "آسیب_پذیری",
    "متنباز": "متن_باز",
    "متن_باز": "متن_باز",
    "گیتهاب": "گیت_هاب",
    "گیت_هاب": "گیت_هاب",
    "هوشمصنوعی": "هوش_مصنوعی",
    "هوش_مصنوعی": "هوش_مصنوعی",
    "جاوااسکریپت": "جاوااسکریپت",
    "جاوا_اسکریپت": "جاوااسکریپت",
    "قانونگذاری": "قانون_گذاری",
    "قانون_گذاری": "قانون_گذاری",
    "روزصفر": "روز_صفر",
    "روز_صفر": "روز_صفر",
    "شرکتهایفناوری": "شرکت_های_فناوری",
    "شرکت_های_فناوری": "شرکت_های_فناوری",
    "فرانتاند": "فرانت_اند",
    "فرانت_اند": "فرانت_اند",
    "بکاند": "بک_اند",
    "بک_اند": "بک_اند",
    "اوپنسورس": "اوپن_سورس",
    "اوپن_سورس": "اوپن_سورس",
}

CVE_RE = re.compile(r"\bCVE-\d{4}-\d{4,7}\b", re.IGNORECASE)
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
BIDI_CONTROL_RE = re.compile(r"[\u200e\u200f\u202a-\u202e\u2066-\u2069]")
HTML_TAG_RE = re.compile(r"<[^>]+>")


def strip_host_www(netloc: str) -> str:
    """Strip port? No, lowercase host and safely remove leading 'www.' only (never lstrip!)."""
    host = netloc.strip().lower()
    return host.removeprefix("www.")


def is_tracking_param(key: str) -> bool:
    low = key.lower()
    return low.startswith("utm_") or low in TRACKING_QUERY_PARAMS


def norm_url(u: str) -> str:
    """Normalize a URL for deduplication while preserving meaningful identity query params.

    Fixes two historical bugs:
    1. Uses .removeprefix('www.') instead of .lstrip('www.') (which corrupted w3.org -> 3.org).
    2. Preserves sorted non-tracking query params so cve.org/CVERecord?id=CVE-X != CVE-Y.
    """
    raw = html.unescape(str(u or "").strip())
    if not raw:
        return ""
    p = urlparse(raw)
    if not p.netloc:
        return ""
    host = strip_host_www(p.netloc)
    path = p.path.rstrip("/")
    kept_params = [
        (k, v)
        for k, v in parse_qsl(p.query, keep_blank_values=False)
        if not is_tracking_param(k)
    ]
    kept_params.sort(key=lambda kv: (kv[0].lower(), kv[1]))
    query = urlencode(kept_params)
    # Ignore bare homepages (no path AND no meaningful query params)
    if not path and not query:
        return ""
    if query:
        return f"{host}{path}?{query}"
    return f"{host}{path}"


def validate_url_quality(u: str) -> list[str]:
    """Validate a source URL against CodeHub hygiene rules."""
    issues: list[str] = []
    raw = str(u or "").strip()
    if not raw:
        return ["Empty source URL."]
    if BIDI_CONTROL_RE.search(raw):
        issues.append(f"Invisible BiDi character inside URL: {raw!r}")
    unesc = html.unescape(raw)
    p = urlparse(unesc)
    if p.scheme not in ("https", "http"):
        issues.append(f"Invalid URL scheme ({p.scheme!r}): {unesc}")
        return issues
    host = strip_host_www(p.netloc)
    if not host:
        issues.append(f"URL missing hostname: {unesc}")
        return issues
    if host in SHORTENER_DOMAINS:
        issues.append(f"Opaque URL shortener forbidden ({host}): {unesc}")
    low_full = unesc.lower()
    for pat in REDIRECT_PATTERNS:
        if pat in low_full:
            issues.append(f"Unresolved redirect URL forbidden: {unesc}")
    if any(is_tracking_param(k) for k, _ in parse_qsl(p.query, keep_blank_values=True)):
        issues.append(f"Tracking query parameter present in URL: {unesc}")
    path = p.path.rstrip("/")
    if not path and not p.query and host in GENERIC_NEWS_HOMEPAGES:
        issues.append(f"Generic homepage URL is not a valid article source ({host}): {unesc}")
    return issues


def extract_cve_ids(values: list[str] | str) -> list[str]:
    """Extract sorted unique uppercase CVE IDs from strings or URLs."""
    items = [values] if isinstance(values, str) else list(values)
    found: set[str] = set()
    for item in items:
        for m in CVE_RE.findall(str(item or "")):
            found.add(m.upper())
    return sorted(found)


def extract_urls_from_html(raw_html: str) -> list[str]:
    """Extract unique direct canonical URLs from <a href="..."> excluding the channel footer."""
    seen: list[str] = []
    for m in re.finditer(r'href=["\']([^"\']+)["\']', raw_html):
        url = html.unescape(m.group(1).strip())
        if not url or url.rstrip("/") == CHANNEL_URL:
            continue
        if url not in seen:
            seen.append(url)
    return seen


def strip_html_for_length(raw_html: str) -> str:
    """Return rendered plain text as Telegram counts it (tags removed, HTML entities unescaped)."""
    return html.unescape(HTML_TAG_RE.sub("", raw_html))


def utf16_length(plain_text: str) -> int:
    """Return Telegram Bot API length in UTF-16 code units."""
    return len(plain_text.encode("utf-16-le")) // 2


def render_length(raw_html: str) -> tuple[int, int, str]:
    """Return (codepoint_len, utf16_len, rendered_text) for Telegram HTML."""
    rendered = strip_html_for_length(raw_html).strip()
    return len(rendered), utf16_length(rendered), rendered


def extract_hashtags(raw_html: str) -> list[str]:
    """Extract hashtag tokens (without leading '#') outside HTML tags and URLs."""
    no_href = re.sub(r'href=["\'][^"\']*["\']', "", raw_html)
    plain = strip_html_for_length(no_href)
    # Remove bare URLs so URL fragments (#section) aren't treated as hashtags
    plain = re.sub(r"https?://\S+", "", plain)
    return re.findall(r"(?<!\S)#([A-Za-z0-9_\u0600-\u06ff\u200c]+)", plain)


def normalize_hashtag_token(tag: str) -> str:
    """Convert ZWNJ inside hashtags to '_' and map known variants to canonical tags.

    Telegram breaks hashtag entities on U+200C (ZWNJ), splitting e.g. #برنامه‌نویسی into #برنامه.
    """
    cleaned = tag.lstrip("#").replace("\u200c", "_")
    cleaned = re.sub(r"_+", "_", cleaned).strip("_")
    lookup_key = cleaned.replace("_", "").lower()
    if lookup_key in CANONICAL_HASHTAG_MAP:
        return CANONICAL_HASHTAG_MAP[lookup_key]
    return cleaned


def canonicalize_category(raw: str | None) -> str:
    if not raw:
        return ""
    val = str(raw).strip()
    if val in VALID_CATEGORIES:
        return val
    return CATEGORY_ALIASES.get(val.lower(), val)


def canonicalize_meta(meta: dict, slug: str = "", post_html: str = "") -> dict:
    """Normalize legacy meta.json field variants into one canonical dict view."""
    resolved_slug = str(meta.get("slug") or slug or "").strip()

    raw_cat = (
        meta.get("category")
        or meta.get("pillar")
        or meta.get("domain")
        or meta.get("topic_category")
        or ""
    )
    category = canonicalize_category(raw_cat)

    audience = str(
        meta.get("audience")
        or meta.get("primary_audience")
        or meta.get("target_audience")
        or ""
    ).strip()

    credibility = str(
        meta.get("credibility_status") or meta.get("credibility") or ""
    ).strip()

    template = str(
        meta.get("template") or meta.get("format") or meta.get("content_type") or ""
    ).strip()

    event_date = str(meta.get("event_date") or "").strip()
    publication_date = str(
        meta.get("publication_date")
        or meta.get("original_publication_date")
        or meta.get("published_at_source")
        or meta.get("published_date")
        or ""
    ).strip()

    research_notes = str(
        meta.get("research_notes") or meta.get("research_file") or ""
    ).strip()

    # Merge ALL historical source keys + URLs extracted from post.html
    sources: list[str] = []
    for key in ("sources", "source_links", "source_urls", "primary_sources"):
        vals = meta.get(key)
        if isinstance(vals, list):
            for u in vals:
                us = html.unescape(str(u).strip())
                if us and us not in sources:
                    sources.append(us)
        elif isinstance(vals, str) and vals.strip():
            us = html.unescape(vals.strip())
            if us not in sources:
                sources.append(us)
    if post_html:
        for u in extract_urls_from_html(post_html):
            if u not in sources:
                sources.append(u)

    media_paths = [str(x).strip() for x in (meta.get("media_paths") or []) if str(x).strip()]
    intended_action = str(meta.get("intended_action") or "").strip()
    if intended_action == "publish_photo":
        intended_action = "sendPhoto"

    return {
        "slug": resolved_slug,
        "title": str(meta.get("title") or resolved_slug).strip(),
        "category": category,
        "pillar": category,
        "audience": audience,
        "credibility_status": credibility,
        "template": template,
        "event_date": event_date,
        "publication_date": publication_date,
        "research_notes": research_notes,
        "sources": sources,
        "cve_ids": extract_cve_ids([str(meta.get("title") or ""), *sources, strip_html_for_length(post_html)]),
        "media_paths": media_paths,
        "intended_action": intended_action,
        "parse_mode": str(meta.get("parse_mode") or "HTML").strip(),
        "created_at": str(meta.get("created_at") or "").strip(),
    }


def validate_meta(
    raw_meta: dict,
    *,
    root: Path | None = None,
    slug: str = "",
    post_html: str = "",
    require_media: bool = False,
    require_research_notes: bool = False,
    max_story_age_days: int = 10,
) -> list[str]:
    """Validate draft meta.json against canonical CodeHub rules."""
    issues: list[str] = []
    m = canonicalize_meta(raw_meta, slug=slug, post_html=post_html)

    if not m["slug"]:
        issues.append("meta.json missing 'slug'.")
    if not m["title"]:
        issues.append("meta.json missing 'title'.")
    if m["category"] not in VALID_CATEGORIES:
        issues.append(
            f"meta.json category {m['category']!r} is not one of the 7 canonical domains: {VALID_CATEGORIES}"
        )
    if m["audience"] not in VALID_AUDIENCES:
        issues.append(
            f"meta.json audience {m['audience']!r} must be one of {sorted(VALID_AUDIENCES)}."
        )
    if m["credibility_status"] not in VALID_CREDIBILITY:
        issues.append(
            f"meta.json credibility_status {m['credibility_status']!r} must be one of {sorted(VALID_CREDIBILITY)}."
        )
    elif m["credibility_status"] in {"Rumored", "Speculative"}:
        issues.append(
            f"Autonomous publishing blocked for unverified credibility_status={m['credibility_status']!r}."
        )
    if m["intended_action"] and m["intended_action"] not in VALID_INTENDED_ACTIONS:
        issues.append(
            f"meta.json intended_action {m['intended_action']!r} must be one of {sorted(VALID_INTENDED_ACTIONS)}."
        )
    if m["parse_mode"] != "HTML":
        issues.append(f"meta.json parse_mode must be 'HTML', got {m['parse_mode']!r}.")
    if not m["sources"]:
        issues.append("meta.json must include at least one verified URL in 'sources' (or 'source_links').")
    else:
        for u in m["sources"]:
            issues.extend(validate_url_quality(u))

    if require_media and not m["media_paths"]:
        issues.append(
            "Media required: config/autonomous_config.json requires at least one verified image/media file in media_paths."
        )

    for mp in m["media_paths"]:
        if mp.startswith("drafts/"):
            issues.append(
                f"media_paths entry {mp!r} lives inside drafts/ instead of media/generated/ or media/source/."
            )

    if require_research_notes:
        rn = m["research_notes"]
        if not rn:
            issues.append("meta.json missing 'research_notes' path (expected research/<slug>.md).")
        elif root is not None and not (root / rn).exists():
            issues.append(f"Referenced research_notes file not found: {rn}")

    # Freshness check: warn/block stale stories unless event_date is recent or upcoming
    if max_story_age_days > 0:
        today = dt.datetime.now(dt.timezone.utc).date()
        pub_s = m["publication_date"][:10]
        evt_s = m["event_date"][:10]
        pub_d = dt.date.fromisoformat(pub_s) if ISO_DATE_RE.match(pub_s) else None
        evt_d = dt.date.fromisoformat(evt_s) if ISO_DATE_RE.match(evt_s) else None
        if pub_d and (today - pub_d).days > max_story_age_days:
            # Allow older announcement if the event itself is imminent/recent (e.g. export controls taking effect)
            if not (evt_d and (today - evt_d).days <= max_story_age_days):
                issues.append(
                    f"Story appears stale: publication_date={pub_s} ({(today - pub_d).days}d old), event_date={evt_s or 'N/A'}."
                )

    return issues


def detect_media_format(path: Path) -> tuple[str, int | None, int | None, int]:
    """Detect real media format from magic bytes and return (format, width, height, size_bytes)."""
    data = path.read_bytes()
    size = len(data)
    if data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) >= 24:
        w, h = struct.unpack(">II", data[16:24])
        return "PNG", w, h, size
    if data.startswith(b"\xff\xd8"):
        i = 2
        w = h = None
        while i < len(data) - 1:
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            i += 2
            if marker in (0xD8, 0xD9, 0x01) or 0xD0 <= marker <= 0xD7:
                continue
            if i + 2 > len(data):
                break
            seg_len = struct.unpack(">H", data[i : i + 2])[0]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                if i + 7 <= len(data):
                    h, w = struct.unpack(">HH", data[i + 3 : i + 7])
                break
            i += seg_len
        return "JPEG", w, h, size
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "WEBP", None, None, size
    if data[:6] in (b"GIF87a", b"GIF89a"):
        return "GIF", None, None, size
    if len(data) >= 12 and data[4:8] == b"ftyp":
        brand = data[8:12]
        if brand in (b"qt  ",):
            return "MOV", None, None, size
        return "MP4", None, None, size
    return "UNKNOWN", None, None, size


def validate_media_file(path: Path) -> list[str]:
    """Verify media file exists, has real image/video magic bytes, matches extension, and fits sendPhoto rules."""
    issues: list[str] = []
    if not path.exists():
        return [f"Media file not found: {path}"]
    fmt, w, h, size = detect_media_format(path)
    ext = path.suffix.lower()
    if size < 1024:
        issues.append(f"Media file suspiciously tiny ({size} bytes): {path.name}")
    if fmt == "UNKNOWN":
        issues.append(f"Unrecognized media format (magic bytes) for {path.name}")
        return issues
    if ext in ALLOWED_SEND_VIDEO_EXTS:
        if fmt not in ("MP4", "MOV"):
            issues.append(f"Video extension {ext} does not match detected format {fmt}: {path.name}")
        if size > 50 * 1024 * 1024:
            issues.append(f"Video exceeds Telegram Bot API 50MB limit ({size / 1e6:.1f}MB): {path.name}")
    else:
        if fmt == "WEBP":
            issues.append(
                f"WEBP image ({path.name}) should be converted to PNG or JPG for reliable Telegram sendPhoto rendering."
            )
        elif fmt == "PNG" and ext != ".png":
            issues.append(f"Media extension mismatch: {path.name} is actually PNG.")
        elif fmt == "JPEG" and ext not in (".jpg", ".jpeg"):
            issues.append(f"Media extension mismatch: {path.name} is actually JPEG.")
        elif fmt not in ("PNG", "JPEG"):
            issues.append(f"Unsupported photo format {fmt} for Telegram sendPhoto: {path.name}")
        if size > 10 * 1024 * 1024:
            issues.append(f"Photo exceeds Telegram Bot API 10MB limit ({size / 1e6:.1f}MB): {path.name}")
        if w and h:
            ratio = w / h
            if ratio < 0.5 or ratio > 2.5:
                issues.append(f"Extreme image aspect ratio {w}x{h} ({ratio:.2f}) in {path.name}")
    return issues
