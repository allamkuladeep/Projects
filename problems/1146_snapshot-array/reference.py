from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

import bisect
class SnapshotArray:
    def __init__(self, length):
        self.hist = [[(-1, 0)] for _ in range(length)]; self.sid = 0
    def set(self, index, val):
        h = self.hist[index]
        if h[-1][0] == self.sid: h[-1] = (self.sid, val)
        else: h.append((self.sid, val))
    def snap(self):
        self.sid += 1; return self.sid - 1
    def get(self, index, snap_id):
        h = self.hist[index]
        i = bisect.bisect_right(h, (snap_id, float('inf'))) - 1
        return h[i][1]
