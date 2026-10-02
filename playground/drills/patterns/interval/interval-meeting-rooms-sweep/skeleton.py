from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_meeting_rooms(intervals: List[List[int]]) -> int:
    events = []
    for s, e in intervals:
        events.append((s, 1))           # a meeting starts
        events.append((e, -1))          # a meeting ends
    events.sort()                       # at equal times, -1 sorts before +1: free the room first
    active = best = 0
    for _, delta in events:
        # TODO: apply the event to the active count and keep the maximum
        pass
    return best
