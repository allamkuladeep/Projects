from typing import List, Optional
from core.structures import ListNode, TreeNode


def find_peak(nums: List[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        # TODO: rising slope (nums[mid] < nums[mid + 1]) -> lo = mid + 1, else hi = mid
        raise NotImplementedError("TODO: follow the slope")
    return lo
