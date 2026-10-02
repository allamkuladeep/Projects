from typing import List, Optional
from core.structures import ListNode, TreeNode
def sort_colors(nums: List[int]) -> None:
    lo, i, hi = 0, 0, len(nums) - 1
    while i <= hi:
        if nums[i] == 0:
            nums[lo], nums[i] = nums[i], nums[lo]
            lo += 1
            i += 1
        elif nums[i] == 1:
            i += 1
        else:
            nums[hi], nums[i] = nums[i], nums[hi]
            hi -= 1
