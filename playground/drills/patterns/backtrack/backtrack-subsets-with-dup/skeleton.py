from typing import List, Optional
from core.structures import ListNode, TreeNode


def subsets_with_dup(nums: List[int]) -> List[List[int]]:
    nums.sort()
    res, path = [], []

    def backtrack(start):
        res.append(path[:])                 # every node is a subset
        for i in range(start, len(nums)):
            # TODO: skip nums[i] if it equals the previous value tried at this depth (i > start)
            if False:
                continue
            path.append(nums[i])            # choose
            backtrack(i + 1)                # explore
            # TODO: unchoose -- undo the append before trying the next value
            pass

    backtrack(0)
    return res
