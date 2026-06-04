"""
detector.py
Core detection pipeline: orchestrates all stages.
  preprocess → exact (KMP + RK) → winnowing → similarity → scoring → report
"""

from typing import List, Dict, Any

from src.preprocess import normalize, sentence_split
from src.exact import kmp_search, extract_matched_phrases
from src.winnow import winnow_overlap
from src.similarity import ngram_set, jaccard_similarity, tfidf_cosine
from src.scoring import coverage_score, blended_score, risk_label
from src.report import build_report


def detect(
    submission_text: str,
    reference_text: str,
    submission_name: str = "submission",
    reference_name: str = "reference",
    window: int = 40,
) -> Dict[str, Any]:
    """
    Full plagiarism detection pipeline.

    Args:
        submission_text:  raw text of submitted document
        reference_text:   raw text of reference document
        submission_name:  label for submission (filename, etc.)
        reference_name:   label for reference
        window:           character window size for Rabin-Karp / KMP phrase extraction

    Returns:
        report dict (see report.py)
    """

    # ── Stage 1: Preprocess ──────────────────────────────
    sub_norm, _ = normalize(submission_text)
    ref_norm, _ = normalize(reference_text)

    # ── Stage 2: Exact Matching (KMP sentence-level) ─────
    sentences = sentence_split(reference_text)
    kmp_hits = 0
    kmp_total_len = 0
    for sent in sentences:
        sent_norm, _ = normalize(sent)
        if len(sent_norm) < 20:
            continue
        positions = kmp_search(sub_norm, sent_norm)
        if positions:
            kmp_hits += len(positions)
            kmp_total_len += len(sent_norm) * len(positions)

    exact_cov = coverage_score(
        [(0, kmp_total_len)], max(1, len(sub_norm))
    )
    exact_cov = min(1.0, exact_cov)

    # ── Stage 3: Rabin-Karp Matched Phrases ─────────────
    matched_phrases = extract_matched_phrases(sub_norm, ref_norm, window=window)

    # ── Stage 4: Winnowing Overlap ───────────────────────
    w_overlap = winnow_overlap(sub_norm, ref_norm, k=5, t=9)

    # ── Stage 5: Similarity ──────────────────────────────
    sub_ngrams = ngram_set(sub_norm, n=4)
    ref_ngrams = ngram_set(ref_norm, n=4)
    jacc = jaccard_similarity(sub_ngrams, ref_ngrams)
    tfidf = tfidf_cosine(sub_norm, ref_norm)

    # ── Stage 6: Blended Score ───────────────────────────
    score = blended_score(exact_cov, w_overlap, tfidf, jacc)
    risk = risk_label(score)

    # ── Stage 7: Build Report ────────────────────────────
    report = build_report(
        submission_name=submission_name,
        reference_name=reference_name,
        score=score,
        risk=risk,
        exact_coverage=exact_cov,
        winnow_overlap=w_overlap,
        tfidf_score=tfidf,
        jaccard_score=jacc,
        matched_phrases=matched_phrases,
    )
    return report


def detect_from_files(submission_path: str, reference_path: str) -> Dict[str, Any]:
    """Convenience wrapper: read files then run detect()."""
    with open(submission_path, "r", encoding="utf-8") as f:
        sub_text = f.read()
    with open(reference_path, "r", encoding="utf-8") as f:
        ref_text = f.read()
    import os
    return detect(
        sub_text, ref_text,
        submission_name=os.path.basename(submission_path),
        reference_name=os.path.basename(reference_path),
    )
