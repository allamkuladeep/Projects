from typing import List, Optional
from core.structures import ListNode, TreeNode


def can_partition_k(nums: List[int], k: int) -> bool:
    total = sum(nums)
    if total % k:
        return False
    target = total // k
    if max(nums) > target:
        return False
    n = len(nums)
    fill = [-1] * (1 << n)            # fill[mask]: amount in the open bucket, -1 = unreachable
    fill[0] = 0
    for mask in range(1 << n):
        if fill[mask] < 0:
            continue
        for i in range(n):
            if not mask >> i & 1 and fill[mask] + nums[i] <= target:
                # TODO: fill[mask | 1 << i] = (fill[mask] + nums[i]) % target
                raise NotImplementedError("TODO: add nums[i] to the open bucket")
    return fill[(1 << n) - 1] == 0
