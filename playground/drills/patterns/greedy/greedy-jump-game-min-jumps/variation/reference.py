from typing import List, Optional
from core.structures import ListNode, TreeNode


def can_jump(nums: List[int]) -> bool:
    far = 0
    for i, x in enumerate(nums):
        if i > far:
            return False
        far = max(far, i + x)
    return True
