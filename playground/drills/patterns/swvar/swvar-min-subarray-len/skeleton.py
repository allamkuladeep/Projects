from typing import List, Optional
from core.structures import ListNode, TreeNode
def min_subarray_len(target: int, nums: List[int]) -> int:
    n = len(nums)
    best = n + 1
    l = s = 0
    for r, x in enumerate(nums):
        s += x
        while s >= target:          # valid: try to shrink
            # TODO: record the window length r - l + 1 in best (keep the minimum)
            s -= nums[l]
            l += 1
    return best if best <= n else 0
