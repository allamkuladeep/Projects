from typing import List, Optional
from core.structures import ListNode, TreeNode
import random
from bisect import bisect_left
class WeightedPicker:
    def __init__(self, weights: List[int], rng: random.Random):
        self.rng = rng
        self.prefix = []
        total = 0
        for w in weights:
            total += w
            self.prefix.append(total)
    def pick_index(self) -> int:
        # TODO: r = self.rng.randint(1, total weight); return the first index whose prefix sum is >= r
        return 0
