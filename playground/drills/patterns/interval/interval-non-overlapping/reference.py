from typing import List, Optional
from core.structures import ListNode, TreeNode


def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    intervals.sort(key=lambda iv: iv[1])
    kept = 0
    last_end = float("-inf")
    for start, end in intervals:
        if start >= last_end:
            kept += 1
            last_end = end
    return len(intervals) - kept
