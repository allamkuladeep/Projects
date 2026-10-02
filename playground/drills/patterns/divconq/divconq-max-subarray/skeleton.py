from typing import List, Optional
from core.structures import ListNode, TreeNode


def max_subarray(nums: List[int]) -> int:
    def best(lo, hi):
        if lo == hi:
            return nums[lo]
        mid = (lo + hi) // 2
        left = best(lo, mid)
        right = best(mid + 1, hi)
        # TODO: best sum crossing mid = best suffix of nums[lo..mid] + best prefix of nums[mid+1..hi]
        cross = None
        raise NotImplementedError("TODO: compute the crossing sum")
        return max(left, right, cross)

    return best(0, len(nums) - 1)
