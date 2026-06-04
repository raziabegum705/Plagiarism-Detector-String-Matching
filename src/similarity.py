"""
similarity.py
Paraphrase-level similarity using:
  - n-gram Jaccard overlap
  - TF-IDF Cosine similarity
"""

from typing import Set
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def ngram_set(text: str, n: int = 4) -> Set[str]:
    """
    Generate the set of n-gram strings from word-tokenized text.
    e.g., ngram_set("the quick brown fox", 3)
          -> {"the quick brown", "quick brown fox"}
    """
    tokens = text.split()
    return {" ".join(tokens[i: i + n]) for i in range(len(tokens) - n + 1)}


def jaccard_similarity(a: Set[str], b: Set[str]) -> float:
    """
    Jaccard index = |intersection| / |union|
    Measures set-overlap between n-gram bags.
    Returns value in [0.0, 1.0].
    """
    if not a and not b:
        return 0.0
    return len(a & b) / max(1, len(a | b))


def tfidf_cosine(text_a: str, text_b: str) -> float:
    """
    Compute TF-IDF cosine similarity between two documents.
    Handles vocabulary with 1-2 gram features.
    Returns value in [0.0, 1.0].
    """
    if not text_a.strip() or not text_b.strip():
        return 0.0
    try:
        vectorizer = TfidfVectorizer(min_df=1, ngram_range=(1, 2))
        matrix = vectorizer.fit_transform([text_a, text_b])
        score = cosine_similarity(matrix[0], matrix[1])[0][0]
        return float(score)
    except Exception:
        return 0.0
