from typing import List, Optional
from core.structures import ListNode, TreeNode


def reverse_in_place(nums: List[int]) -> None:
    l, r = 0, len(nums) - 1
    while l < r:
        nums[l], nums[r] = nums[r], nums[l]
        l += 1
        r -= 1
