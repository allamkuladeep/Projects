from typing import List, Optional
from core.structures import ListNode, TreeNode
def max_overlap(intervals: List[List[int]]) -> int:
    if not intervals:
        return 0
    xs = sorted({x for iv in intervals for x in iv})
    # TODO: map every coordinate in xs to its index in xs (its compressed rank)
    idx = {}
    diff = [0] * (len(xs) + 1)
    for l, r in intervals:
        diff[idx[l]] += 1
        diff[idx[r] + 1] -= 1
    best = cur = 0
    for d in diff:
        cur += d
        best = max(best, cur)
    return best
