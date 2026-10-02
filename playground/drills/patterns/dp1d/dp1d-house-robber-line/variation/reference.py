from typing import List, Optional
from core.structures import ListNode, TreeNode


def _line(nums):
    take, skip = 0, 0
    for x in nums:
        take, skip = skip + x, max(take, skip)
    return max(take, skip)


def rob_circle(nums: List[int]) -> int:
    if len(nums) == 1:
        return nums[0]
    return max(_line(nums[1:]), _line(nums[:-1]))
