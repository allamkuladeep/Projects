from typing import List, Optional
from core.structures import ListNode, TreeNode
import random
class Shuffler:
    def __init__(self, nums: List[int], rng: random.Random):
        self.rng = rng
        self.original = list(nums)
    def shuffle(self) -> List[int]:
        a = list(self.original)
        for i in range(len(a) - 1, 0, -1):
            # TODO: j = self.rng.randint(0, i); swap a[i] and a[j]
            raise NotImplementedError("TODO: one Fisher-Yates swap")
        return a
    def reset(self) -> List[int]:
        return list(self.original)
