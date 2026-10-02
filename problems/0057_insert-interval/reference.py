from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def insert(self, intervals, newInterval):
        out = []; s, e = newInterval; i = 0; n = len(intervals)
        while i < n and intervals[i][1] < s: out.append(intervals[i]); i += 1
        while i < n and intervals[i][0] <= e:
            s = min(s, intervals[i][0]); e = max(e, intervals[i][1]); i += 1
        out.append([s, e]); out.extend(intervals[i:])
        return out
