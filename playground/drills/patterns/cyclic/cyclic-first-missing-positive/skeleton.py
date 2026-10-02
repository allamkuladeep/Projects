from typing import List, Optional
from core.structures import ListNode, TreeNode
def first_missing_positive(nums: List[int]) -> int:
    n = len(nums)
    i = 0
    while i < n:
        v = nums[i]
        if 1 <= v <= n and nums[v - 1] != v:
            # TODO: swap v into its home slot v - 1; keep i (the value swapped in still needs placing)
            raise NotImplementedError("TODO: swap nums[i] and nums[v - 1]")
        else:
            i += 1
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    return n + 1
