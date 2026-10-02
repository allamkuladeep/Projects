from typing import List, Optional
from core.structures import ListNode, TreeNode


def pairs_within(a: List[int], d: int) -> int:
    """Number of pairs with a[r] - a[l] <= d in the sorted list a."""
    count, l = 0, 0
    for r in range(len(a)):
        while a[r] - a[l] > d:
            l += 1
        # TODO: every l' in [l, r) pairs with r -- add them
        pass
    return count


def kth_smallest_distance(nums: List[int], k: int) -> int:
    a = sorted(nums)
    lo, hi = 0, a[-1] - a[0]
    while lo < hi:
        mid = (lo + hi) // 2
        if pairs_within(a, mid) >= k:
            hi = mid
        else:
            lo = mid + 1
    return lo
