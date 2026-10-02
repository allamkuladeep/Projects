from typing import List, Optional
from core.structures import ListNode, TreeNode


def count_distinct(nums: List[int]) -> int:
    return len(set(nums))
