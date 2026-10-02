from typing import List, Optional
from core.structures import ListNode, TreeNode
def pivot_index(nums: List[int]) -> int:
    total = sum(nums)
    left = 0                # sum of nums[:i]
    for i, x in enumerate(nums):
        # TODO: the right side is total - left - x; return i when it equals left
        left += x
    return -1
