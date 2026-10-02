from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

import heapq
class Solution:
    def kClosest(self, points, k):
        return [p for _, p in heapq.nsmallest(k, ((x*x+y*y, [x, y]) for x, y in points))]
