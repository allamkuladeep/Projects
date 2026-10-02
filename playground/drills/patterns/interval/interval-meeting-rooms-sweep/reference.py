from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_meeting_rooms(intervals: List[List[int]]) -> int:
    events = []
    for s, e in intervals:
        events.append((s, 1))
        events.append((e, -1))
    events.sort()
    active = best = 0
    for _, delta in events:
        active += delta
        best = max(best, active)
    return best
