from typing import List, Optional
from core.structures import ListNode, TreeNode


def range_argmin_queries(nums: List[int], queries: List[List[int]]) -> List[int]:
    n = len(nums)

    def better(i: int, j: int) -> int:
        if nums[j] < nums[i] or (nums[j] == nums[i] and j < i):
            return j
        return i

    log = [0] * (n + 1)
    for i in range(2, n + 1):
        log[i] = log[i // 2] + 1
    table = [list(range(n))]
    k = 1
    while (1 << k) <= n:
        prev, half = table[-1], 1 << (k - 1)
        table.append([better(prev[i], prev[i + half]) for i in range(n - (1 << k) + 1)])
        k += 1
    out = []
    for l, r in queries:
        k = log[r - l + 1]
        out.append(better(table[k][l], table[k][r - (1 << k) + 1]))
    return out
