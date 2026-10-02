from typing import List, Optional
from core.structures import ListNode, TreeNode


import bisect


def subset_sums(items):
    """All 2^len(items) subset sums (with repeats), built by doubling."""
    sums = [0]
    for x in items:
        sums += [s + x for s in sums]
    return sums


def count_subsets_at_most(weights: List[int], limit: int) -> int:
    half = len(weights) // 2
    left = subset_sums(weights[:half])
    right = sorted(subset_sums(weights[half:]))
    total = 0
    for a in left:
        # TODO: add how many right sums are <= limit - a (an upper-bound binary search)
        raise NotImplementedError("TODO: count the right-half partners of a")
    return total
