from typing import List, Optional
from core.structures import ListNode, TreeNode


def merge(intervals: List[List[int]]) -> List[List[int]]:
    intervals.sort(key=lambda iv: iv[0])
    merged = []
    for start, end in intervals:
        if merged and start <= merged[-1][1]:
            # TODO: overlap -- extend the last merged interval's end
            pass
        else:
            merged.append([start, end])
    return merged
