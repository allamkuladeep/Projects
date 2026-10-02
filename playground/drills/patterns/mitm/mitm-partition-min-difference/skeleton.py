from typing import List, Optional
from core.structures import ListNode, TreeNode


import bisect


def sums_by_size(items):
    """by[k] = sorted list of the sums of all k-element subsets of items."""
    by = [[] for _ in range(len(items) + 1)]
    for mask in range(1 << len(items)):
        s = k = 0
        for i, x in enumerate(items):
            if mask >> i & 1:
                s += x
                k += 1
        by[k].append(s)
    for lst in by:
        lst.sort()
    return by


def minimum_difference(nums: List[int]) -> int:
    n = len(nums) // 2
    total = sum(nums)
    left, right = sums_by_size(nums[:n]), sums_by_size(nums[n:])
    best = float("inf")
    for k in range(n + 1):
        options = right[n - k]
        for a in left[k]:
            # group 1 sum = a + b; difference = abs(total - 2 * (a + b)); want b close to total / 2 - a
            # TODO: binary-search options for 2 * b near total - 2 * a and update best with both neighbours
            raise NotImplementedError("TODO: pick the best partner sum b for a")
    return int(best)
