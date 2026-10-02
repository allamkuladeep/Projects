from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

import heapq
class Solution:
    def minMeetingRooms(self, intervals):
        intervals.sort(); h = []
        for s, e in intervals:
            if h and h[0] <= s: heapq.heapreplace(h, e)
            else: heapq.heappush(h, e)
        return len(h)
