"""
winnow.py
k-Shingling + Winnowing fingerprint algorithm.
Produces robust, position-aware fingerprints resistant to minor edits.
"""

import hashlib
from collections import defaultdict
from typing import List, Tuple, Dict


def shingle_tokens(text: str, k: int = 5) -> List[Tuple[int, str]]:
    """
    Generate k-word shingles from normalized text.
    Returns list of (start_token_index, shingle_string).
    """
    tokens = text.split()
    shingles = []
    for i in range(len(tokens) - k + 1):
        shingle = " ".join(tokens[i: i + k])
        shingles.append((i, shingle))
    return shingles


def hash_shingle(shingle: str) -> int:
    """
    Hash a shingle string to an integer (blake2b, 8-byte digest).
    Deterministic and fast.
    """
    return int(hashlib.blake2b(shingle.encode(), digest_size=8).hexdigest(), 16)


def winnow_fingerprints(text: str, k: int = 5, t: int = 9) -> List[Tuple[int, int]]:
    """
    Apply the Winnowing algorithm to produce a compact fingerprint set.

    Args:
        text: normalized text
        k:    shingle size (words)
        t:    guarantee threshold — any match ≥ t tokens is guaranteed detected
    Returns:
        List of (token_position, hash_value) fingerprints (deduplicated sliding minima)

    How it works:
      1. Build k-shingle hashes for the text.
      2. Slide a window of size w = t - k + 1 over the hash sequence.
      3. Keep the minimum hash in each window. Only record when the minimum changes.
      This ensures coverage while suppressing noise.
    """
    w = max(1, t - k + 1)
    shingles = shingle_tokens(text, k)
    if not shingles:
        return []

    hashes = [(pos, hash_shingle(sh)) for pos, sh in shingles]
    fingerprints: List[Tuple[int, int]] = []
    last_min: Tuple[int, int] | None = None

    for i in range(len(hashes) - w + 1):
        window = hashes[i: i + w]
        # pick minimum hash; on tie prefer rightmost (more stable)
        min_entry = min(window, key=lambda x: x[1])
        if min_entry != last_min:
            fingerprints.append(min_entry)
            last_min = min_entry

    return fingerprints


def build_fingerprint_index(
    docs: Dict[str, str], k: int = 5, t: int = 9
) -> Dict[int, List[Tuple[str, int]]]:
    """
    Build an inverted index: hash_value -> list of (doc_id, token_position).
    Args:
        docs: {doc_id: normalized_text}
    Returns:
        inverted index dict
    """
    inv: Dict[int, List[Tuple[str, int]]] = defaultdict(list)
    for doc_id, text in docs.items():
        for pos, h in winnow_fingerprints(text, k=k, t=t):
            inv[h].append((doc_id, pos))
    return inv


def winnow_overlap(
    sub_text: str, ref_text: str, k: int = 5, t: int = 9
) -> float:
    """
    Compute overlap ratio between two documents based on shared fingerprints.
    Returns a value in [0.0, 1.0].
    """
    sub_fps = set(h for _, h in winnow_fingerprints(sub_text, k, t))
    ref_fps = set(h for _, h in winnow_fingerprints(ref_text, k, t))
    if not sub_fps:
        return 0.0
    shared = sub_fps & ref_fps
    return len(shared) / len(sub_fps)
