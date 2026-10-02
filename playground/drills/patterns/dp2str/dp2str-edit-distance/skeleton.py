from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_distance(a: str, b: str) -> int:
    m = len(b)
    prev = list(range(m + 1))          # row i - 1: a[:0] -> b[:j] costs j inserts
    for i in range(1, len(a) + 1):
        cur = [i] + [0] * m            # a[:i] -> "" costs i deletes
        for j in range(1, m + 1):
            # TODO: equal chars copy prev[j-1]; else 1 + min(prev[j], cur[j-1], prev[j-1])
            raise NotImplementedError("TODO: fill cur[j]")
        prev = cur
    return prev[m]
