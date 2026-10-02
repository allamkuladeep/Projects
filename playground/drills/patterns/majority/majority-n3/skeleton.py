from typing import List, Optional
from core.structures import ListNode, TreeNode
def majority_elements(nums: List[int]) -> List[int]:
    c1 = c2 = None
    n1 = n2 = 0
    for x in nums:
        if x == c1:
            n1 += 1
        elif x == c2:
            n2 += 1
        elif n1 == 0:
            c1, n1 = x, 1
        elif n2 == 0:
            c2, n2 = x, 1
        else:
            # TODO: x differs from both candidates -- cancel one vote from each
            pass
    limit = len(nums) // 3
    return [c for c in (c1, c2) if c is not None and nums.count(c) > limit]
