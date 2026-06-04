"""
scoring.py
Combines exact coverage, winnowing overlap, TF-IDF, and Jaccard
into a single blended 0–100 plagiarism score.
Also merges contiguous match spans for clean reporting.
"""

from typing import List, Tuple
from dataclasses import dataclass


@dataclass
class MatchSpan:
    start: int
    end: int
    text: str
    source: str = ""


def merge_spans(spans: List[Tuple[int, int]], gap: int = 5) -> List[Tuple[int, int]]:
    """
    Merge overlapping or near-adjacent spans.
    Args:
        spans: list of (start, length) tuples
        gap:   merge spans within this many chars of each other
    Returns:
        merged list of (start, end) tuples
    """
    if not spans:
        return []
    intervals = [(s, s + l) for s, l in spans]
    intervals.sort()
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1] + gap:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def coverage_score(matches: List[Tuple[int, int]], text_len: int) -> float:
    """
    Calculate fraction of submission text covered by exact matches.
    Args:
        matches:  list of (start_pos, match_length)
        text_len: total length of submission text
    Returns:
        coverage in [0.0, 1.0]
    """
    if not matches or text_len == 0:
        return 0.0
    covered = [False] * text_len
    for start, length in matches:
        for i in range(start, min(start + length, text_len)):
            covered[i] = True
    return sum(covered) / text_len


def blended_score(
    exact_coverage: float,
    winnow_overlap: float,
    tfidf_score: float,
    jaccard_score: float,
) -> int:
    """
    Compute a weighted blended plagiarism score 0–100.

    Weights:
      - Exact match coverage  : 40%  (strongest signal)
      - Winnowing fingerprint  : 30%  (near-duplicate detection)
      - TF-IDF cosine         : 20%  (paraphrase-level)
      - Jaccard n-gram        : 10%  (surface similarity)
    """
    score = (
        0.40 * exact_coverage
        + 0.30 * winnow_overlap
        + 0.20 * tfidf_score
        + 0.10 * jaccard_score
    )
    return min(100, int(round(score * 100)))


def risk_label(score: int) -> str:
    """Return a human-readable risk label based on score."""
    if score >= 85:
        return "🔴 HIGH RISK — Likely Plagiarized"
    elif score >= 65:
        return "🟠 MODERATE — Review Recommended"
    elif score >= 35:
        return "🟡 LOW — Possible Similarity"
    else:
        return "🟢 CLEAN — Likely Original"
