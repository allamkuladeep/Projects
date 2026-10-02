from typing import List, Optional
from core.structures import ListNode, TreeNode
from bisect import bisect_left


def count_less_distinct(nums: List[int], queries: List[int]) -> List[int]:
    u = sorted(set(nums))
    return [bisect_left(u, q) for q in queries]
