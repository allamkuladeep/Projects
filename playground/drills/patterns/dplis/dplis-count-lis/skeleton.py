from typing import List, Optional
from core.structures import ListNode, TreeNode


MOD = 1_000_000_007


def count_lis(nums: List[int]) -> int:
    n = len(nums)
    length = [1] * n      # LIS length ending at i
    count = [1] * n       # number of LIS ending at i with that length
    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                # TODO: longer via j -> take length[j] + 1 and count[j]; equal -> add count[j]
                raise NotImplementedError("TODO: combine the state at j into i")
    best = max(length)
    return sum(c for l, c in zip(length, count) if l == best) % MOD
