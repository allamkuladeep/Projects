from typing import List, Optional
from core.structures import ListNode, TreeNode


def search_rotated(nums: List[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:               # left half [lo, mid] is sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:                                   # right half [mid, hi] is sorted
            # TODO: if target is inside (nums[mid], nums[hi]] go right, otherwise go left
            raise NotImplementedError("TODO: pick the half when the right side is sorted")
    return -1
