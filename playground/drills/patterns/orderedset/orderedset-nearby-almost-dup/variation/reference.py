from typing import List, Optional
from core.structures import ListNode, TreeNode

import bisect


def max_sum_at_most_k(nums: List[int], k: int) -> int:
    prefixes = [0]
    best = None
    p = 0
    for x in nums:
        p += x
        i = bisect.bisect_left(prefixes, p - k)
        if i < len(prefixes):
            cand = p - prefixes[i]
            if best is None or cand > best:
                best = cand
        bisect.insort(prefixes, p)
    return best
