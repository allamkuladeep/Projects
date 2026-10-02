from typing import List, Optional
from core.structures import ListNode, TreeNode
def two_sum(nums: List[int], target: int) -> List[int]:
    first = {}                      # value -> first index where it appeared
    for j, x in enumerate(nums):
        # TODO: look up target - x in `first`; if it is there, return [that index, j]
        first.setdefault(x, j)      # keep the earliest index of x
    return []
