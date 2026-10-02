from typing import List, Optional
from core.structures import ListNode, TreeNode


def days_needed(weights: List[int], cap: int) -> int:
    days, load = 1, 0
    for w in weights:
        # TODO: start a new day when w does not fit on top of the current load
        raise NotImplementedError("TODO: greedy loading")
    return days


def ship_within_days(weights: List[int], days: int) -> int:
    lo, hi = max(weights), sum(weights)
    while lo < hi:
        mid = (lo + hi) // 2
        if days_needed(weights, mid) <= days:
            hi = mid
        else:
            lo = mid + 1
    return lo
