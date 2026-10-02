from typing import List, Optional
from core.structures import ListNode, TreeNode


def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    intervals.sort(key=lambda iv: iv[1])
    kept = 0
    last_end = float("-inf")
    for start, end in intervals:
        # TODO: keep this interval when it starts at or after last_end (update kept and last_end)
        pass
    return len(intervals) - kept
