from typing import List, Optional
from core.structures import ListNode, TreeNode
def missing_number(nums: List[int]) -> int:
    n = len(nums)
    i = 0
    while i < n:
        v = nums[i]
        if v < n and nums[v] != v:
            nums[i], nums[v] = nums[v], v
        else:
            i += 1
    for i in range(n):
        if nums[i] != i:
            return i
    return n
