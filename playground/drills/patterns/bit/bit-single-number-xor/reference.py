from typing import List, Optional
from core.structures import ListNode, TreeNode
def single_number(nums: List[int]) -> int:
    acc = 0
    for x in nums:
        acc ^= x
    return acc
