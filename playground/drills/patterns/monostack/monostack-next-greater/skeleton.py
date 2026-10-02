from typing import List, Optional
from core.structures import ListNode, TreeNode


def next_greater(nums: List[int]) -> List[int]:
    ans = [-1] * len(nums)
    stack = []                      # indices waiting for their answer
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            # TODO: x answers the index on top of the stack -- record it and pop
            raise NotImplementedError("TODO: resolve the top index with x")
        stack.append(i)
    return ans
