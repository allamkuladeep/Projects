from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

import random
class RandomizedSet:
    def __init__(self): self.a = []; self.pos = {}
    def insert(self, val):
        if val in self.pos: return False
        self.pos[val] = len(self.a); self.a.append(val); return True
    def remove(self, val):
        if val not in self.pos: return False
        i = self.pos[val]; last = self.a[-1]
        self.a[i] = last; self.pos[last] = i
        self.a.pop(); del self.pos[val]; return True
    def getRandom(self): return random.choice(self.a)
