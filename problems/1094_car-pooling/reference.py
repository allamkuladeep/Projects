from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def carPooling(self, trips, capacity):
        d = [0]*1002
        for p, a, b in trips: d[a] += p; d[b] -= p
        cur = 0
        for x in d:
            cur += x
            if cur > capacity: return False
        return True
