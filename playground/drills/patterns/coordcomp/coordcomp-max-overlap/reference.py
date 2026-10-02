from typing import List, Optional
from core.structures import ListNode, TreeNode
def max_overlap(intervals: List[List[int]]) -> int:
    if not intervals:
        return 0
    xs = sorted({x for iv in intervals for x in iv})
    idx = {x: i for i, x in enumerate(xs)}
    diff = [0] * (len(xs) + 1)
    for l, r in intervals:
        diff[idx[l]] += 1
        diff[idx[r] + 1] -= 1
    best = cur = 0
    for d in diff:
        cur += d
        if cur > best:
            best = cur
    return best
