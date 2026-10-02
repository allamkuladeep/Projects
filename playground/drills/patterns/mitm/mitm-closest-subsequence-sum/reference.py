from typing import List, Optional
from core.structures import ListNode, TreeNode


import bisect


def subset_sums(items):
    """All 2^len(items) subset sums (with repeats), built by doubling."""
    sums = [0]
    for x in items:
        sums += [s + x for s in sums]
    return sums


def min_abs_difference(nums: List[int], goal: int) -> int:
    half = len(nums) // 2
    left = subset_sums(nums[:half])
    right = sorted(set(subset_sums(nums[half:])))
    m = len(right)
    best = abs(goal)
    for a in set(left):
        want = goal - a
        i = bisect.bisect_left(right, want)
        if i < m:
            d = right[i] - want
            if d < best:
                best = d
        if i:
            d = want - right[i - 1]
            if d < best:
                best = d
        if best == 0:
            break
    return best
