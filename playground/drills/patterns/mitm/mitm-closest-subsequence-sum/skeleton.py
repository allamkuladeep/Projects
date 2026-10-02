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
    right = sorted(subset_sums(nums[half:]))
    best = abs(goal)                        # the empty subsequence
    for a in left:
        want = goal - a
        i = bisect.bisect_left(right, want)
        # TODO: compare a + right[i] and a + right[i - 1] (when those indices exist) against goal
        raise NotImplementedError("TODO: check the two neighbours of want in right")
    return best
