from typing import List, Optional
from core.structures import ListNode, TreeNode
def missing_number(nums: List[int]) -> int:
    n = len(nums)
    i = 0
    while i < n:
        v = nums[i]
        if v < n and nums[v] != v:
            # TODO: swap nums[i] into its home slot v; keep i (the value swapped in still needs placing)
            raise NotImplementedError("TODO: swap nums[i] and nums[v]")
        else:
            i += 1
    for i in range(n):
        if nums[i] != i:
            return i
    return n
