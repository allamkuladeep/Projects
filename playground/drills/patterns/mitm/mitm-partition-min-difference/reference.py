from typing import List, Optional
from core.structures import ListNode, TreeNode


import bisect


def sums_by_size(items):
    by = [[] for _ in range(len(items) + 1)]
    sums, sizes = [0], [0]
    for x in items:
        sums += [s + x for s in sums]
        sizes += [k + 1 for k in sizes]
    for s, k in zip(sums, sizes):
        by[k].append(s)
    for lst in by:
        lst.sort()
    return by


def minimum_difference(nums: List[int]) -> int:
    n = len(nums) // 2
    total = sum(nums)
    left, right = sums_by_size(nums[:n]), sums_by_size(nums[n:])
    best = None
    for k in range(n + 1):
        options = right[n - k]
        m = len(options)
        for a in left[k]:
            want = total - 2 * a          # ideal value of 2 * b
            i = bisect.bisect_left(options, want / 2)
            for j in (i - 1, i):
                if 0 <= j < m:
                    d = abs(total - 2 * (a + options[j]))
                    if best is None or d < best:
                        best = d
    return best
