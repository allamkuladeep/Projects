from typing import List, Optional
from core.structures import ListNode, TreeNode
def two_singles(nums: List[int]) -> List[int]:
    d = 0
    for x in nums:
        d ^= x
    low = d & -d                # a bit where the two singles differ
    a = 0
    for x in nums:
        if x & low:
            a ^= x
    b = d ^ a
    return [min(a, b), max(a, b)]
