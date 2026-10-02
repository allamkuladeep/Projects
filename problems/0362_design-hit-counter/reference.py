from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class HitCounter:
    def __init__(self): self.t = [0]*300; self.h = [0]*300
    def hit(self, timestamp):
        i = timestamp % 300
        if self.t[i] != timestamp: self.t[i] = timestamp; self.h[i] = 0
        self.h[i] += 1
    def getHits(self, timestamp):
        return sum(h for t, h in zip(self.t, self.h) if timestamp - t < 300)
