from typing import List, Optional
from core.structures import ListNode, TreeNode


def interval_intersection(first: List[List[int]], second: List[List[int]]) -> List[List[int]]:
    i = j = 0
    out = []
    while i < len(first) and j < len(second):
        lo = max(first[i][0], second[j][0])
        hi = min(first[i][1], second[j][1])
        # TODO: record [lo, hi] when it is a real (non-empty) overlap
        if first[i][1] < second[j][1]:  # the one that ends first cannot overlap anything further
            i += 1
        else:
            j += 1
    return out
