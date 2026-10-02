from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_jumps(nums: List[int]) -> int:
    n = len(nums)
    jumps = 0
    end = 0
    far = 0
    for i in range(n - 1):
        far = max(far, i + nums[i])
        if i == end:
            if far <= i:
                return -1
            jumps += 1
            end = far
            if end >= n - 1:
                break
    return jumps
