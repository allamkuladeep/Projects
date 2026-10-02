from typing import List, Optional
from core.structures import ListNode, TreeNode
from math import gcd


def range_gcd_queries(nums: List[int], queries: List[List[int]]) -> List[int]:
    n = len(nums)
    log = [0] * (n + 1)
    for i in range(2, n + 1):
        log[i] = log[i // 2] + 1
    table = [list(nums)]
    k = 1
    while (1 << k) <= n:
        prev, half = table[-1], 1 << (k - 1)
        table.append(list(map(gcd, prev, prev[half:])))
        k += 1
    out = []
    for l, r in queries:
        k = log[r - l + 1]
        out.append(gcd(table[k][l], table[k][r - (1 << k) + 1]))
    return out
