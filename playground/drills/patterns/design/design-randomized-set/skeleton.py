from typing import List, Optional
from core.structures import ListNode, TreeNode
import random
class RandomizedSet:
    def __init__(self, rng: random.Random):
        self.rng = rng
        self.vals = []          # dense list of members
        self.pos = {}           # member -> index in vals
    def insert(self, val: int) -> bool:
        if val in self.pos:
            return False
        self.pos[val] = len(self.vals)
        self.vals.append(val)
        return True
    def remove(self, val: int) -> bool:
        if val not in self.pos:
            return False
        # TODO: move the last value into val's slot, update its index, pop the last slot, delete val from pos
        raise NotImplementedError("TODO: swap-with-last removal")
    def get_random(self) -> int:
        return self.vals[self.rng.randrange(len(self.vals))]
