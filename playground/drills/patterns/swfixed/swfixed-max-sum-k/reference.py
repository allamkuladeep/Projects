from typing import List, Optional
from core.structures import ListNode, TreeNode
def max_sum_window(nums: List[int], k: int) -> int:
    s = sum(nums[:k])
    best = s
    for r in range(k, len(nums)):
        s += nums[r] - nums[r - k]
        if s > best:
            best = s
    return best
