from typing import List, Optional
from core.structures import ListNode, TreeNode


def insert(intervals: List[List[int]], new_interval: List[int]) -> List[List[int]]:
    out = []
    lo, hi = new_interval
    i, n = 0, len(intervals)
    while i < n and intervals[i][1] < lo:          # entirely before
        out.append(intervals[i])
        i += 1
    while i < n and intervals[i][0] <= hi:         # overlaps or touches
        lo = min(lo, intervals[i][0])
        hi = max(hi, intervals[i][1])
        i += 1
    out.append([lo, hi])
    out.extend(intervals[i:])
    return out
