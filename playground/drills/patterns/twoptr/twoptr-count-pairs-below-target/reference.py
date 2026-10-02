from typing import List, Optional
from core.structures import ListNode, TreeNode


def count_pairs_below(nums: List[int], target: int) -> int:
    l, r = 0, len(nums) - 1
    count = 0
    while l < r:
        if nums[l] + nums[r] < target:
            count += r - l      # nums[l] pairs with every index l+1..r
            l += 1
        else:
            r -= 1
    return count
