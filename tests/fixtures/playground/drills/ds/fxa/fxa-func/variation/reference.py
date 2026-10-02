from typing import List, Optional
from collections import Counter
from core.structures import ListNode, TreeNode


def count_repeated(nums: List[int]) -> int:
    return sum(1 for c in Counter(nums).values() if c >= 2)
