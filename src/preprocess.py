"""
preprocess.py
Text normalization: lowercase, strip punctuation, collapse whitespace.
Keeps a character-offset map so matched spans can be highlighted in the original.
"""

import re
import unicodedata
from typing import Tuple, List


def normalize(text: str) -> Tuple[str, List[int]]:
    """
    Normalize text for matching.
    Returns:
        normalized_text (str): cleaned lowercase text
        idx_map (List[int]): idx_map[i] = position in original text for char i in normalized
    """
    idx_map = []
    out = []
    for i, ch in enumerate(text):
        ch = unicodedata.normalize("NFKC", ch)
        if ch.isspace():
            if out and out[-1] != " ":
                out.append(" ")
                idx_map.append(i)
        elif ch.isalnum():
            out.append(ch.lower())
            idx_map.append(i)
        else:
            # treat punctuation as space boundary
            if out and out[-1] != " ":
                out.append(" ")
                idx_map.append(i)

    normalized = re.sub(r"\s+", " ", "".join(out)).strip()
    return normalized, idx_map


def tokenize(text: str) -> List[str]:
    """Split normalized text into word tokens."""
    return text.split()


def sentence_split(text: str) -> List[str]:
    """
    Split raw text into sentences (simple heuristic).
    Useful for sentence-level plagiarism reporting.
    """
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    return [s.strip() for s in sentences if len(s.strip()) > 10]
