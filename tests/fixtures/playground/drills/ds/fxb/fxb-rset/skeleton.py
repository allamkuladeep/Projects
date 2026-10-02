from typing import List, Optional
import random
from core.structures import ListNode, TreeNode


class RandomizedSet:
    def __init__(self, rng: random.Random):
        self.rng = rng
        self.vals = []
        self.pos = {}

    def insert(self, val: int) -> bool:
        if val in self.pos:
            return False
        # TODO: append val and record its index
        raise NotImplementedError("TODO: insert val")

    def remove(self, val: int) -> bool:
        if val not in self.pos:
            return False
        # TODO: move the last value into val's slot, then pop
        raise NotImplementedError("TODO: remove val")

    def get_random(self) -> int:
        return self.vals[self.rng.randrange(len(self.vals))]
