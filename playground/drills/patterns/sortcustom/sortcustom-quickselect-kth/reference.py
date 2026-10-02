from typing import List, Optional
from core.structures import ListNode, TreeNode
import random
def kth_largest(nums: List[int], k: int, rng: random.Random) -> int:
    a = list(nums)
    target = len(a) - k                 # index in ascending order
    while True:
        p = a[rng.randint(0, len(a) - 1)]
        less = [x for x in a if x < p]
        greater = [x for x in a if x > p]
        equal = len(a) - len(less) - len(greater)
        if target < len(less):
            a = less
        elif target < len(less) + equal:
            return p
        else:
            target -= len(less) + equal
            a = greater
