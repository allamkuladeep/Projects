from typing import List, Optional
from core.structures import ListNode, TreeNode
import random
def _sort(a: List[int], lo: int, hi: int, rng: random.Random) -> None:
    if lo >= hi:
        return
    p = a[rng.randint(lo, hi)]
    lt, i, gt = lo, lo, hi
    while i <= gt:
        if a[i] < p:
            a[lt], a[i] = a[i], a[lt]
            lt += 1
            i += 1
        elif a[i] > p:
            # TODO: swap a[i] into the > p region at gt and shrink gt (do not advance i)
            raise NotImplementedError("TODO: move a[i] to the > p region")
        else:
            i += 1
    _sort(a, lo, lt - 1, rng)
    _sort(a, gt + 1, hi, rng)
def quick_sort(nums: List[int], rng: random.Random) -> None:
    _sort(nums, 0, len(nums) - 1, rng)
