from typing import List, Optional
from core.structures import ListNode, TreeNode
def int_sqrt(x: int) -> int:
    lo, hi = 0, x
    while lo < hi:
        mid = (lo + hi + 1) // 2
        ok = False      # TODO: ok is True when mid * mid <= x
        if ok:
            lo = mid
        else:
            hi = mid - 1
    return lo
