from typing import List, Optional
from core.structures import ListNode, TreeNode
def majority_or_minus_one(nums: List[int]) -> int:
    cand, count = None, 0
    for x in nums:                      # phase 1: vote
        if count == 0:
            cand = x
        count += 1 if x == cand else -1
    # TODO: phase 2 -- return cand only if it appears more than len(nums) // 2 times, else -1
    return cand if cand is not None else -1
