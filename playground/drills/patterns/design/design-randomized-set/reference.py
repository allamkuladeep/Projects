from typing import List, Optional
from core.structures import ListNode, TreeNode
import random
class RandomizedSet:
    def __init__(self, rng: random.Random):
        self.rng = rng
        self.vals = []
        self.pos = {}
    def insert(self, val: int) -> bool:
        if val in self.pos:
            return False
        self.pos[val] = len(self.vals)
        self.vals.append(val)
        return True
    def remove(self, val: int) -> bool:
        if val not in self.pos:
            return False
        i = self.pos.pop(val)
        last = self.vals.pop()
        if i < len(self.vals):
            self.vals[i] = last
            self.pos[last] = i
        return True
    def get_random(self) -> int:
        return self.vals[self.rng.randrange(len(self.vals))]
