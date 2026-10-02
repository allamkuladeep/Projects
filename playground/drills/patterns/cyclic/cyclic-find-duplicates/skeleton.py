from typing import List, Optional
from core.structures import ListNode, TreeNode
def find_duplicates(nums: List[int]) -> List[int]:
    res = []
    for x in nums:
        j = abs(x) - 1          # the slot owned by value |x|
        # TODO: if nums[j] is already negative, |x| is a duplicate (record it); else negate nums[j]
        pass
    return res
