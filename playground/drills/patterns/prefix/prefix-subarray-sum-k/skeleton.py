from typing import List, Optional
from core.structures import ListNode, TreeNode
def subarray_sum(nums: List[int], k: int) -> int:
    seen = {0: 1}           # prefix sum -> how many times it occurred (empty prefix included)
    s = 0
    count = 0
    for x in nums:
        s += x
        # TODO: add the number of earlier prefixes equal to s - k
        seen[s] = seen.get(s, 0) + 1
    return count
