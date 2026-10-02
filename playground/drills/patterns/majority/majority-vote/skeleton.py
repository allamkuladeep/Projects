from typing import List, Optional
from core.structures import ListNode, TreeNode
def majority_element(nums: List[int]) -> int:
    cand, count = None, 0
    for x in nums:
        if count == 0:
            cand = x            # start a new candidate
        # TODO: vote -- count goes up by 1 when x == cand, down by 1 otherwise
    return cand
