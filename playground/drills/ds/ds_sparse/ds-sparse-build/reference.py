from typing import List, Optional
from core.structures import ListNode, TreeNode


def build_sparse_table(nums: List[int]) -> List[List[int]]:
    n = len(nums)
    if n == 0:
        return []
    table = [list(nums)]
    k = 1
    while (1 << k) <= n:
        prev = table[k - 1]
        half = 1 << (k - 1)
        table.append([a if a < b else b for a, b in zip(prev, prev[half:])])
        k += 1
    return table
