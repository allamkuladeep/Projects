from typing import List, Optional
from core.structures import ListNode, TreeNode


def solve_n_queens(n: int) -> List[List[str]]:
    res = []
    queens = []
    cols, diag, anti = set(), set(), set()

    def backtrack(r):
        if r == n:
            res.append(["." * c + "Q" + "." * (n - c - 1) for c in queens])
            return
        for c in range(n):
            if c in cols or (r - c) in diag or (r + c) in anti:
                continue
            queens.append(c)
            cols.add(c)
            diag.add(r - c)
            anti.add(r + c)
            backtrack(r + 1)
            queens.pop()
            cols.remove(c)
            diag.remove(r - c)
            anti.remove(r + c)

    backtrack(0)
    return res
