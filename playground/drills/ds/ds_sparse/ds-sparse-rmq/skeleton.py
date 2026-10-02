from typing import List, Optional
from core.structures import ListNode, TreeNode


def range_min_queries(nums: List[int], queries: List[List[int]]) -> List[int]:
    n = len(nums)
    log = [0] * (n + 1)
    for i in range(2, n + 1):
        log[i] = log[i // 2] + 1
    table = [list(nums)]
    k = 1
    while (1 << k) <= n:
        prev, half = table[-1], 1 << (k - 1)
        table.append([min(prev[i], prev[i + half]) for i in range(n - (1 << k) + 1)])
        k += 1
    out = []
    for l, r in queries:
        k = log[r - l + 1]
        # TODO: min of the window of length 2**k starting at l and the one ending at r
        raise NotImplementedError("TODO: answer with two overlapping windows")
    return out
