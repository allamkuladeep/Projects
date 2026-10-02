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
        # TODO: build row k with n - 2**k + 1 entries, each the min of two row k-1 entries `half` apart
        raise NotImplementedError("TODO: combine two half-windows")
        k += 1
    return table
