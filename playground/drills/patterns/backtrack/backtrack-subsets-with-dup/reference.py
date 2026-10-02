from typing import List, Optional
from core.structures import ListNode, TreeNode


def subsets_with_dup(nums: List[int]) -> List[List[int]]:
    nums.sort()
    res, path = [], []

    def backtrack(start):
        res.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()

    backtrack(0)
    return res
