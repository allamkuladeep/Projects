from typing import List, Optional
from core.structures import ListNode, TreeNode


def lower_bound(nums: List[int], x: int) -> int:
    """First index i with nums[i] >= x (len(nums) if none)."""
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def search_range(nums: List[int], target: int) -> List[int]:
    first = lower_bound(nums, target)
    if first == len(nums) or nums[first] != target:
        return [-1, -1]
    return [first, lower_bound(nums, target + 1) - 1]
