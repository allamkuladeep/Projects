from typing import List, Optional
from core.structures import ListNode, TreeNode
def subarray_sum(nums: List[int], k: int) -> int:
    seen = {0: 1}
    s = 0
    count = 0
    for x in nums:
        s += x
        count += seen.get(s - k, 0)
        seen[s] = seen.get(s, 0) + 1
    return count
