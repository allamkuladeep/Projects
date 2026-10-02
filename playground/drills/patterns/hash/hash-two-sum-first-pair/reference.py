from typing import List, Optional
from core.structures import ListNode, TreeNode
def two_sum(nums: List[int], target: int) -> List[int]:
    first = {}
    for j, x in enumerate(nums):
        i = first.get(target - x)
        if i is not None:
            return [i, j]
        first.setdefault(x, j)
    return []
