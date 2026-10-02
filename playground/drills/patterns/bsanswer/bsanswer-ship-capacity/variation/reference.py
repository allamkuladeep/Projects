from typing import List, Optional
from core.structures import ListNode, TreeNode


def _fits(pos: List[int], m: int, d: int) -> bool:
    count, last = 1, pos[0]
    for p in pos[1:]:
        if p - last >= d:
            count += 1
            last = p
            if count >= m:
                return True
    return count >= m


def max_min_distance(position: List[int], m: int) -> int:
    pos = sorted(position)
    lo, hi = 1, pos[-1] - pos[0]
    while lo < hi:
        mid = (lo + hi + 1) // 2        # upper mid: lo = mid must make progress
        if _fits(pos, m, mid):
            lo = mid
        else:
            hi = mid - 1
    return lo
