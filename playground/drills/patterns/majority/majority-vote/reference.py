from typing import List, Optional
from core.structures import ListNode, TreeNode
def majority_element(nums: List[int]) -> int:
    cand, count = None, 0
    for x in nums:
        if count == 0:
            cand = x
        count += 1 if x == cand else -1
    return cand
