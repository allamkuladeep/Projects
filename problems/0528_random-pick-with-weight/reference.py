from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

import random, bisect
class Solution:
    def __init__(self, w):
        self.pre = []; s = 0
        for x in w: s += x; self.pre.append(s)
    def pickIndex(self):
        return bisect.bisect_left(self.pre, random.uniform(0, self.pre[-1]) if False else random.random()*self.pre[-1] + 1e-12)
