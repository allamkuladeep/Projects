from typing import List, Optional
from core.structures import ListNode, TreeNode


def permute_unique(nums: List[int]) -> List[List[int]]:
    nums.sort()
    n = len(nums)
    used = [False] * n
    res, path = [], []

    def backtrack():
        if len(path) == n:
            res.append(path[:])
            return
        for i in range(n):
            if used[i]:
                continue
            # TODO: skip i when nums[i] == nums[i - 1] and nums[i - 1] is not in use
            if False:
                continue
            # TODO: choose nums[i] (mark used, append), explore, then unchoose both
            raise NotImplementedError("TODO: choose / explore / unchoose")

    backtrack()
    return res
