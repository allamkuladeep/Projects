from typing import List, Optional
from core.structures import ListNode, TreeNode


def count_pairs_below(nums: List[int], target: int) -> int:
    l, r = 0, len(nums) - 1
    count = 0
    while l < r:
        if nums[l] + nums[r] < target:
            # TODO: every index in (l, r] pairs with l -- add them all, then advance l
            raise NotImplementedError("TODO: count the pairs for l, then move l right")
        else:
            r -= 1          # the sum is too big: the largest value cannot pair with l
    return count
