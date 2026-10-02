from typing import List, Optional
from core.structures import ListNode, TreeNode


def _count_at_most(nums: List[int], x: int) -> int:
    l, r = 0, len(nums) - 1
    count = 0
    while l < r:
        if nums[l] + nums[r] <= x:
            count += r - l
            l += 1
        else:
            r -= 1
    return count


def count_pairs_in_range(nums: List[int], lo: int, hi: int) -> int:
    return _count_at_most(nums, hi) - _count_at_most(nums, lo - 1)
