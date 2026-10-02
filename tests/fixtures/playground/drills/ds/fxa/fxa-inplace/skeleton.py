from typing import List, Optional
from core.structures import ListNode, TreeNode


def reverse_in_place(nums: List[int]) -> None:
    l, r = 0, len(nums) - 1
    while l < r:
        # TODO: swap nums[l] and nums[r]
        l += 1
        r -= 1
