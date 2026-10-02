from typing import List, Optional
from core.structures import ListNode, TreeNode


def can_partition_k(nums: List[int], k: int) -> bool:
    total = sum(nums)
    if total % k:
        return False
    target = total // k
    if max(nums) > target:
        return False
    nums = sorted(nums)
    n = len(nums)
    fill = [-1] * (1 << n)
    fill[0] = 0
    for mask in range(1 << n):
        f = fill[mask]
        if f < 0:
            continue
        for i in range(n):
            x = nums[i]
            if f + x > target:
                break
            if not mask >> i & 1:
                nm = mask | 1 << i
                if fill[nm] < 0:
                    fill[nm] = (f + x) % target
    return fill[(1 << n) - 1] == 0
