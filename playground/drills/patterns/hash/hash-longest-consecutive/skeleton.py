from typing import List, Optional
from core.structures import ListNode, TreeNode
def longest_consecutive(nums: List[int]) -> int:
    s = set(nums)
    best = 0
    for x in s:
        if x - 1 not in s:          # x is the head of a run
            # TODO: walk y = x, x + 1, ... while y is in s, then update best with the run length
            raise NotImplementedError("TODO: measure the run that starts at x")
    return best
