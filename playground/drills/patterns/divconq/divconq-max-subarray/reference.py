from typing import List, Optional
from core.structures import ListNode, TreeNode


def max_subarray(nums: List[int]) -> int:
    def best(lo, hi):
        if lo == hi:
            return nums[lo]
        mid = (lo + hi) // 2
        left = best(lo, mid)
        right = best(mid + 1, hi)
        s, suffix = 0, float("-inf")
        for i in range(mid, lo - 1, -1):
            s += nums[i]
            suffix = max(suffix, s)
        s, prefix = 0, float("-inf")
        for i in range(mid + 1, hi + 1):
            s += nums[i]
            prefix = max(prefix, s)
        return max(left, right, suffix + prefix)

    return best(0, len(nums) - 1)
