from typing import List, Optional
from core.structures import ListNode, TreeNode
def subsets(nums: List[int]) -> List[List[int]]:
    n = len(nums)
    res = []
    for mask in range(1 << n):
        res.append([nums[i] for i in range(n) if (mask >> i) & 1])
    return res
