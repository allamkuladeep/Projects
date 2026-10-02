from typing import List, Optional
from core.structures import ListNode, TreeNode


def max_alternating_sum(nums: List[int]) -> int:
    odd, even = float("-inf"), 0
    for x in nums:
        odd, even = max(odd, even + x), max(even, odd - x)
    return int(odd)
