from typing import List, Optional
from core.structures import ListNode, TreeNode
import random
def _sort(a: List[int], lo: int, hi: int, rng: random.Random) -> None:
    while lo < hi:
        p = a[rng.randint(lo, hi)]
        lt, i, gt = lo, lo, hi
        while i <= gt:
            if a[i] < p:
                a[lt], a[i] = a[i], a[lt]
                lt += 1
                i += 1
            elif a[i] > p:
                a[gt], a[i] = a[i], a[gt]
                gt -= 1
            else:
                i += 1
        # recurse into the smaller side, loop on the larger one (keeps the stack O(log n))
        if lt - lo < hi - gt:
            _sort(a, lo, lt - 1, rng)
            lo = gt + 1
        else:
            _sort(a, gt + 1, hi, rng)
            hi = lt - 1
def quick_sort(nums: List[int], rng: random.Random) -> None:
    _sort(nums, 0, len(nums) - 1, rng)
