from typing import List, Optional
from core.structures import ListNode, TreeNode


def can_partition(nums: List[int]) -> bool:
    total = sum(nums)
    if total % 2:
        return False
    half = total // 2
    can = [True] + [False] * half
    for x in nums:
        for s in range(half, x - 1, -1):
            if can[s - x]:
                can[s] = True
        if can[half]:
            return True
    return can[half]
