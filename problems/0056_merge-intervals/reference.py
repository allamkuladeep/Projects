from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def merge(self, intervals):
        intervals.sort(); out = []
        for s, e in intervals:
            if out and s <= out[-1][1]: out[-1][1] = max(out[-1][1], e)
            else: out.append([s, e])
        return out
