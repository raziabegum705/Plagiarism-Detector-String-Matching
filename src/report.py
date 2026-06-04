"""
report.py
Generates a human-readable plagiarism report and optionally saves it.
"""

import os
import json
from datetime import datetime
from typing import List, Dict, Any


def build_report(
    submission_name: str,
    reference_name: str,
    score: int,
    risk: str,
    exact_coverage: float,
    winnow_overlap: float,
    tfidf_score: float,
    jaccard_score: float,
    matched_phrases: List[str],
    algorithm: str = "KMP + Rabin-Karp + Winnowing + TF-IDF",
) -> Dict[str, Any]:
    """Build a structured report dictionary."""
    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "submission": submission_name,
        "reference": reference_name,
        "algorithm": algorithm,
        "scores": {
            "overall": score,
            "risk_label": risk,
            "exact_coverage_pct": round(exact_coverage * 100, 2),
            "winnow_overlap_pct": round(winnow_overlap * 100, 2),
            "tfidf_cosine": round(tfidf_score, 4),
            "jaccard": round(jaccard_score, 4),
        },
        "matched_phrases": matched_phrases[:15],  # top 15
        "total_matches_found": len(matched_phrases),
    }


def print_report(report: Dict[str, Any]) -> None:
    """Pretty-print the report to terminal."""
    line = "─" * 60
    print(f"\n{line}")
    print("  📄  PLAGIARISM DETECTION REPORT")
    print(f"{line}")
    print(f"  Time       : {report['timestamp']}")
    print(f"  Submission : {report['submission']}")
    print(f"  Reference  : {report['reference']}")
    print(f"  Algorithm  : {report['algorithm']}")
    print(f"{line}")

    s = report["scores"]
    print(f"  Overall Score     : {s['overall']} / 100")
    print(f"  Risk Level        : {s['risk_label']}")
    print(f"  Exact Coverage    : {s['exact_coverage_pct']}%")
    print(f"  Winnow Overlap    : {s['winnow_overlap_pct']}%")
    print(f"  TF-IDF Cosine     : {s['tfidf_cosine']}")
    print(f"  Jaccard Similarity: {s['jaccard']}")
    print(f"{line}")

    phrases = report["matched_phrases"]
    if phrases:
        print(f"  Matched Phrases ({report['total_matches_found']} found, showing ≤15):")
        for i, p in enumerate(phrases[:15], 1):
            print(f"   {i:>2}. \"{p[:80]}\"")
    else:
        print("  No exact matched phrases found.")
    print(f"{line}\n")


def save_report(report: Dict[str, Any], output_dir: str = "reports") -> str:
    """Save report as JSON to the reports directory. Returns file path."""
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"report_{timestamp}.json"
    path = os.path.join(output_dir, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    return path
