from typing import List, Optional
from core.structures import ListNode, TreeNode


def move_zeros(nums: List[int]) -> None:
    w = 0
    for r in range(len(nums)):
        if nums[r] != 0:
            nums[w], nums[r] = nums[r], nums[w]
            w += 1
