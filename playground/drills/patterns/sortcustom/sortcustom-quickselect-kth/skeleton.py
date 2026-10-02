from typing import List, Optional
from core.structures import ListNode, TreeNode
import random
def kth_largest(nums: List[int], k: int, rng: random.Random) -> int:
    a = list(nums)
    target = len(a) - k                 # index in ascending order
    while True:
        p = a[rng.randint(0, len(a) - 1)]
        less = [x for x in a if x < p]
        equal = len(a) - len(less) - sum(1 for x in a if x > p)
        # TODO: if target < len(less) keep `less`; if target < len(less) + equal return p;
        #       otherwise keep the > p values and shift target down by len(less) + equal
        raise NotImplementedError("TODO: choose the side that holds index target")
