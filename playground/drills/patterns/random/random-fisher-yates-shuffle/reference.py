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
            j = self.rng.randint(0, i)
            a[i], a[j] = a[j], a[i]
        return a
    def reset(self) -> List[int]:
        return list(self.original)
