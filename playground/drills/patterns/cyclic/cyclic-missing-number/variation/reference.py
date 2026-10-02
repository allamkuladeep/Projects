from typing import List, Optional
from core.structures import ListNode, TreeNode
def find_disappeared(nums: List[int]) -> List[int]:
    for x in nums:
        j = abs(x) - 1
        if nums[j] > 0:
            nums[j] = -nums[j]
    return [i + 1 for i, x in enumerate(nums) if x > 0]
