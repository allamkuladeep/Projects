from typing import List, Optional
from core.structures import ListNode, TreeNode
def find_duplicates(nums: List[int]) -> List[int]:
    res = []
    for x in nums:
        j = abs(x) - 1
        if nums[j] < 0:
            res.append(abs(x))
        else:
            nums[j] = -nums[j]
    return res
