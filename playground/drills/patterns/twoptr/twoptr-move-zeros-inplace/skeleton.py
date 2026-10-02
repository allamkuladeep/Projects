from typing import List, Optional
from core.structures import ListNode, TreeNode


def move_zeros(nums: List[int]) -> None:
    w = 0                               # nums[:w] is the finished non-zero prefix
    for r in range(len(nums)):
        if nums[r] != 0:
            # TODO: swap nums[w] and nums[r] so the non-zero value joins the prefix
            w += 1
