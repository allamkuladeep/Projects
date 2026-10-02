from typing import List, Optional
from core.structures import ListNode, TreeNode
def subsets(nums: List[int]) -> List[List[int]]:
    n = len(nums)
    res = []
    for mask in range(1 << n):
        subset = []
        for i in range(n):
            # TODO: include nums[i] when bit i of mask is set
            pass
        res.append(subset)
    return res
