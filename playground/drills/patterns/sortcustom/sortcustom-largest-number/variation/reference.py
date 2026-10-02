from typing import List, Optional
from core.structures import ListNode, TreeNode
def frequency_sort(nums: List[int]) -> List[int]:
    count = {}
    for x in nums:
        count[x] = count.get(x, 0) + 1
    return sorted(nums, key=lambda x: (count[x], -x))
