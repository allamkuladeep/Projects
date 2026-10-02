from typing import List, Optional
from core.structures import ListNode, TreeNode
def pivot_index(nums: List[int]) -> int:
    total = sum(nums)
    left = 0
    for i, x in enumerate(nums):
        if left == total - left - x:
            return i
        left += x
    return -1
