from typing import List, Optional
from core.structures import ListNode, TreeNode
def majority_or_minus_one(nums: List[int]) -> int:
    cand, count = None, 0
    for x in nums:
        if count == 0:
            cand = x
        count += 1 if x == cand else -1
    if cand is not None and sum(1 for x in nums if x == cand) > len(nums) // 2:
        return cand
    return -1
