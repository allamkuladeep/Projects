from typing import List, Optional
from core.structures import ListNode, TreeNode


def hours_needed(piles: List[int], k: int) -> int:
    return sum((p + k - 1) // k for p in piles)


def min_eating_speed(piles: List[int], h: int) -> int:
    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if hours_needed(piles, mid) <= h:
            hi = mid            # mid works: the answer is mid or smaller
        else:
            lo = mid + 1        # too slow
    return lo
