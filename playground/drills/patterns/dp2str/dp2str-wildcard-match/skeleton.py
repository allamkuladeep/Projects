from typing import List, Optional
from core.structures import ListNode, TreeNode


def is_match(s: str, p: str) -> bool:
    m = len(p)
    prev = [False] * (m + 1)            # row for s[:0]
    prev[0] = True
    for j in range(1, m + 1):
        prev[j] = prev[j - 1] and p[j - 1] == "*"
    for i in range(1, len(s) + 1):
        cur = [False] * (m + 1)
        for j in range(1, m + 1):
            # TODO: '*' -> cur[j-1] or prev[j]; '?' or equal char -> prev[j-1]; else False
            raise NotImplementedError("TODO: fill cur[j]")
        prev = cur
    return prev[m]
