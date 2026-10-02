from typing import List, Optional
from core.structures import ListNode, TreeNode


MOD = 1_000_000_007


def count_lis(nums: List[int]) -> int:
    n = len(nums)
    length = [1] * n
    count = [1] * n
    for i in range(n):
        x = nums[i]
        li, ci = 1, 1
        for j in range(i):
            if nums[j] < x:
                lj = length[j] + 1
                if lj > li:
                    li, ci = lj, count[j]
                elif lj == li:
                    ci += count[j]
        length[i], count[i] = li, ci % MOD
    best = max(length)
    return sum(c for l, c in zip(length, count) if l == best) % MOD
