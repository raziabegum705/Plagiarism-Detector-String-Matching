"""
exact.py
Exact string matching using:
  - KMP (Knuth-Morris-Pratt) Algorithm
  - Rabin-Karp Windowed Hashing
Both operate on normalized (lowercase, space-only) text.
"""

from typing import List, Tuple


# ─────────────────────────────────────────────
# KMP Algorithm
# ─────────────────────────────────────────────

def _build_lps(pattern: str) -> List[int]:
    """
    Build the Longest Prefix Suffix (LPS) array for KMP.
    lps[i] = length of longest proper prefix of pattern[0..i]
             which is also a suffix.
    Time: O(m), Space: O(m)
    """
    m = len(pattern)
    lps = [0] * m
    length = 0  # length of previous longest prefix-suffix
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                # Use previously computed lps value
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps


def kmp_search(text: str, pattern: str) -> List[int]:
    """
    Search for all occurrences of `pattern` in `text` using KMP.
    Returns list of start indices in text where pattern is found.
    Time: O(n + m)
    """
    if not pattern or not text:
        return []

    n, m = len(text), len(pattern)
    lps = _build_lps(pattern)
    result = []

    i = 0  # index for text
    j = 0  # index for pattern

    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == m:
                result.append(i - j)
                j = lps[j - 1]
        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return result


# ─────────────────────────────────────────────
# Rabin-Karp Algorithm
# ─────────────────────────────────────────────

def rabin_karp_windows(
    text: str, reference: str,
    window: int = 50,
    base: int = 256,
    mod: int = 10**9 + 7
) -> List[Tuple[int, int]]:
    """
    Slide a window of `window` characters across `text`; hash each window.
    Pre-hash all windows of `reference`. Return matching (text_pos, ref_pos) pairs.

    Time: O(n + m) average,  Space: O(m/window)
    Args:
        text:      submission (normalized)
        reference: reference document (normalized)
        window:    character window size (default 50)
    Returns:
        list of (start_in_text, start_in_ref) tuples for exact matches
    """
    if len(text) < window or len(reference) < window:
        return []

    h_pow = pow(base, window - 1, mod)

    # ── Build reference hash table ──────────────────────
    ref_hashes: dict[int, List[int]] = {}
    rh = 0
    for ch in reference[:window]:
        rh = (rh * base + ord(ch)) % mod
    ref_hashes.setdefault(rh, []).append(0)

    for i in range(window, len(reference)):
        rh = ((rh - ord(reference[i - window]) * h_pow) % mod + mod) % mod
        rh = (rh * base + ord(reference[i])) % mod
        ref_hashes.setdefault(rh, []).append(i - window + 1)

    # ── Slide over submission ───────────────────────────
    results: List[Tuple[int, int]] = []
    th = 0
    for ch in text[:window]:
        th = (th * base + ord(ch)) % mod

    def _verify(ti: int, ri: int) -> bool:
        return text[ti: ti + window] == reference[ri: ri + window]

    if th in ref_hashes:
        for rj in ref_hashes[th]:
            if _verify(0, rj):
                results.append((0, rj))

    for i in range(window, len(text)):
        th = ((th - ord(text[i - window]) * h_pow) % mod + mod) % mod
        th = (th * base + ord(text[i])) % mod
        if th in ref_hashes:
            for rj in ref_hashes[th]:
                if _verify(i - window + 1, rj):
                    results.append((i - window + 1, rj))

    return results


def extract_matched_phrases(
    submission: str, reference: str,
    window: int = 40
) -> List[str]:
    """
    Return the actual matched text snippets (deduped) using Rabin-Karp.
    """
    matches = rabin_karp_windows(submission, reference, window=window)
    phrases = list({submission[s: s + window] for s, _ in matches})
    return phrases
