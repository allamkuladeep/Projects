from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

import heapq
class MedianFinder:
    def __init__(self): self.lo = []; self.hi = []   # lo is a max-heap via negation
    def addNum(self, num):
        heapq.heappush(self.lo, -num)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))
        if len(self.hi) > len(self.lo): heapq.heappush(self.lo, -heapq.heappop(self.hi))
    def findMedian(self):
        if len(self.lo) > len(self.hi): return float(-self.lo[0])
        return (-self.lo[0] + self.hi[0]) / 2
