from typing import List, Optional
from core.structures import ListNode, TreeNode


def can_partition(nums: List[int]) -> bool:
    total = sum(nums)
    if total % 2:
        return False
    half = total // 2
    can = [True] + [False] * half          # can[s]: some subset of the numbers so far sums to s
    for x in nums:
        for s in range(half, x - 1, -1):   # reverse: x used at most once
            # TODO: s becomes reachable when s - x was reachable before x
            raise NotImplementedError("TODO: update can[s] with number x")
    return can[half]
