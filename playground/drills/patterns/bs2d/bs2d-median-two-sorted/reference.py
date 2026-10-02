from typing import List, Optional
from core.structures import ListNode, TreeNode


def find_median(a: List[int], b: List[int]) -> float:
    if len(a) > len(b):
        a, b = b, a                       # binary search the shorter array
    m, n = len(a), len(b)
    half = (m + n + 1) // 2
    INF = float("inf")
    lo, hi = 0, m
    while lo <= hi:
        i = (lo + hi) // 2                # elements taken from a
        j = half - i                      # elements taken from b
        a_left = a[i - 1] if i > 0 else -INF
        a_right = a[i] if i < m else INF
        b_left = b[j - 1] if j > 0 else -INF
        b_right = b[j] if j < n else INF
        if a_left > b_right:
            hi = i - 1
        elif b_left > a_right:
            lo = i + 1
        else:
            left_max = max(a_left, b_left)
            if (m + n) % 2:
                return float(left_max)
            return (left_max + min(a_right, b_right)) / 2.0
    raise ValueError("inputs are not sorted")
