from typing import List, Optional
from core.structures import ListNode, TreeNode


def combine(n: int, k: int) -> List[List[int]]:
    res, path = [], []

    def backtrack(start):
        if len(path) == k:
            res.append(path[:])
            return
        need = k - len(path)
        for x in range(start, n - need + 2):     # leave room for the remaining picks
            path.append(x)
            backtrack(x + 1)
            path.pop()

    backtrack(1)
    return res
