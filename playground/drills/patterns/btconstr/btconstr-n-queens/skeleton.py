from typing import List, Optional
from core.structures import ListNode, TreeNode


def solve_n_queens(n: int) -> List[List[str]]:
    res = []
    queens = []                         # queens[r] = column of the queen in row r
    cols, diag, anti = set(), set(), set()

    def backtrack(r):
        if r == n:
            res.append(["." * c + "Q" + "." * (n - c - 1) for c in queens])
            return
        for c in range(n):
            # TODO: skip c if its column, its r - c diagonal or its r + c anti-diagonal is taken
            if False:
                continue
            # TODO: place the queen (queens + all three sets), recurse into row r + 1, then remove it
            raise NotImplementedError("TODO: choose / explore / unchoose")

    backtrack(0)
    return res
