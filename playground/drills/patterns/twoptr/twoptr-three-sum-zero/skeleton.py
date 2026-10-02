from typing import List, Optional
from core.structures import ListNode, TreeNode


def three_sum(nums: List[int]) -> List[List[int]]:
    nums.sort()
    res = []
    n = len(nums)
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue                    # same first value -> same triplets
        l, r = i + 1, n - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if s < 0:
                l += 1
            elif s > 0:
                r -= 1
            else:
                # TODO: record [nums[i], nums[l], nums[r]], then move l and r past equal values
                raise NotImplementedError("TODO: record the triplet and skip duplicates")
    return res
