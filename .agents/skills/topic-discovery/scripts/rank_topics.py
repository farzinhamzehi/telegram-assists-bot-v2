#!/usr/bin/env python3
"""Deduplicate, filter, and rank discovered CodeHub tech/AI topics."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[4]
QUEUE_PATH = ROOT / "research" / "topic_queue.json"
RADAR_PATH = ROOT / "research" / "topic_radar.md"

REQUIRED_FIELDS = [
    "topic_title",
    "category",
    "discovery_date",
    "original_publication_date",
    "source_links",
    "short_explanation",
    "why_it_matters",
    "importance_score",
    "recency_score",
    "credibility_status",
    "recommended_format",
    "target_audience",
    "suggested_editorial_angle",
]

CREDIBILITY_WEIGHTS = {
    "Confirmed": 5.0,
    "Reported": 3.5,
    "Rumored": 1.5,
    "Speculative": 1.0,
}

VALID_AUDIENCES = {
    "Beginner",
    "Intermediate",
    "Advanced",
    "General technology audience",
}

STOPWORDS = {
    "the", "a", "an", "of", "to", "in", "on", "for", "and", "or", "with", "by",
    "is", "are", "its", "new", "from", "that", "as", "at", "now", "announces",
    "launches", "releases", "unveils", "reports", "says",
}


def norm_url(u: str) -> str:
    p = urlparse(u.strip())
    path = p.path.rstrip("/")
    if not path:
        return ""  # Do not deduplicate on bare homepage domains like blog.google
    return f"{p.netloc.lower().lstrip('www.')}{path}"


def title_tokens(title: str) -> set[str]:
    words = re.findall(r"[a-z0-9\u0600-\u06ff]+", title.lower())
    return {w for w in words if len(w) > 1 and w not in STOPWORDS}


def is_duplicate(a: dict, b: dict) -> bool:
    if a.get("dedupe_key") and a.get("dedupe_key") == b.get("dedupe_key"):
        return True
    urls_a = {n for u in a.get("source_links", []) if (n := norm_url(u))}
    urls_b = {n for u in b.get("source_links", []) if (n := norm_url(u))}
    if urls_a & urls_b:
        return True
    toks_a = title_tokens(a["topic_title"])
    toks_b = title_tokens(b["topic_title"])
    if not toks_a or not toks_b:
        return False
    jaccard = len(toks_a & toks_b) / len(toks_a | toks_b)
    return jaccard >= 0.45


def merge_topics(base: dict, dup: dict) -> dict:
    merged = dict(base)
    seen_urls = list(dict.fromkeys(base.get("source_links", []) + dup.get("source_links", [])))
    merged["source_links"] = seen_urls
    merged["importance_score"] = max(int(base["importance_score"]), int(dup["importance_score"]))
    merged["recency_score"] = max(int(base["recency_score"]), int(dup["recency_score"]))
    if CREDIBILITY_WEIGHTS.get(dup["credibility_status"], 0) > CREDIBILITY_WEIGHTS.get(
        base["credibility_status"], 0
    ):
        merged["credibility_status"] = dup["credibility_status"]
    merged["merged_duplicates"] = base.get("merged_duplicates", 0) + 1
    return merged


def compute_score(topic: dict) -> float:
    imp = float(topic["importance_score"])
    rec = float(topic["recency_score"])
    cred = CREDIBILITY_WEIGHTS.get(topic["credibility_status"], 1.0)
    return round(imp * 0.55 + rec * 0.30 + cred * 0.15, 2)


def evaluate_publishability(topic: dict) -> tuple[bool, str]:
    if topic["credibility_status"] in {"Rumored", "Speculative"}:
        return False, f"Unverified ({topic['credibility_status']}) — cannot publish as confirmed news"
    if int(topic["importance_score"]) < 3:
        return False, "Low importance (< 3/5) — filtered out as low-value noise"
    if len(topic.get("source_links", [])) == 0:
        return False, "Missing primary source links"
    return True, "Eligible for editorial selection"


def render_radar_md(ranked: list[dict], filtered: list[dict], dup_count: int) -> str:
    lines = [
        "# CodeHub Topic Radar (`research/topic_radar.md`)",
        "",
        f"- **Eligible Ranked Stories:** {len(ranked)}",
        f"- **Filtered / Held Back (Low-Value or Unverified):** {len(filtered)}",
        f"- **Duplicates Merged:** {dup_count}",
        "",
        "## Ranked Editorial Candidates",
        "",
    ]
    for i, t in enumerate(ranked, 1):
        lines.extend(
            [
                f"### {i}. {t['topic_title']} (Priority: {t['priority_score']}/5.0)",
                f"- **Category:** {t['category']} | **Target Audience:** `{t['target_audience']}` | **Format:** {t['recommended_format']}",
                f"- **Dates:** Published `{t['original_publication_date']}` | Discovered `{t['discovery_date']}`",
                f"- **Scores:** Importance `{t['importance_score']}/5`, Recency `{t['recency_score']}/5`, Credibility `{t['credibility_status']}`",
                f"- **Summary:** {t['short_explanation']}",
                f"- **Why It Matters:** {t['why_it_matters']}",
                f"- **Editorial Angle:** {t['suggested_editorial_angle']}",
                f"- **Sources:** " + ", ".join(t["source_links"]),
                "",
            ]
        )
    if filtered:
        lines.extend(["## Filtered / Held-Back Items", ""])
        for t in filtered:
            lines.append(
                f"- **{t['topic_title']}** ({t['category']}, Importance `{t['importance_score']}/5`, `{t['credibility_status']}`): *{t['filter_reason']}*"
            )
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Rank and deduplicate CodeHub topics")
    parser.add_argument("--input", type=Path, required=True, help="Input candidates JSON file")
    args = parser.parse_args()

    raw = json.loads(args.input.read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        print("ERROR: Input JSON must be a list of candidate topics.", file=sys.stderr)
        return 1

    for idx, item in enumerate(raw):
        missing = [f for f in REQUIRED_FIELDS if f not in item]
        if missing:
            print(f"ERROR: Candidate #{idx} missing required fields: {missing}", file=sys.stderr)
            return 1
        if item["target_audience"] not in VALID_AUDIENCES:
            print(
                f"ERROR: Candidate #{idx} invalid target_audience: {item['target_audience']}",
                file=sys.stderr,
            )
            return 1
        if item["credibility_status"] not in CREDIBILITY_WEIGHTS:
            print(
                f"ERROR: Candidate #{idx} invalid credibility_status: {item['credibility_status']}",
                file=sys.stderr,
            )
            return 1

    deduped: list[dict] = []
    dup_count = 0
    for item in raw:
        matched_idx = next((i for i, existing in enumerate(deduped) if is_duplicate(existing, item)), None)
        if matched_idx is not None:
            deduped[matched_idx] = merge_topics(deduped[matched_idx], item)
            dup_count += 1
        else:
            deduped.append(dict(item))

    ranked: list[dict] = []
    filtered: list[dict] = []
    for t in deduped:
        t["priority_score"] = compute_score(t)
        ok, reason = evaluate_publishability(t)
        t["publishable"] = ok
        t["filter_reason"] = reason
        if ok:
            ranked.append(t)
        else:
            filtered.append(t)

    ranked.sort(key=lambda x: (-x["priority_score"], -int(x["importance_score"]), -int(x["recency_score"])))

    QUEUE_PATH.parent.mkdir(parents=True, exist_ok=True)
    QUEUE_PATH.write_text(
        json.dumps(
            {"ranked": ranked, "filtered": filtered, "duplicates_merged": dup_count},
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )
    RADAR_PATH.write_text(render_radar_md(ranked, filtered, dup_count), encoding="utf-8")
    print(
        f"PASS: Ranked {len(ranked)} eligible topics, filtered {len(filtered)}, merged {dup_count} duplicates -> {RADAR_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
