from typing import List, Optional
from core.structures import ListNode, TreeNode

from functools import lru_cache


def diff_ways_to_compute(expression: str) -> List[int]:
    @lru_cache(maxsize=None)
    def solve(expr):
        out = []
        for i, ch in enumerate(expr):
            if ch in "+-*":
                left, right = solve(expr[:i]), solve(expr[i + 1:])
                for a in left:
                    for b in right:
                        out.append(a + b if ch == "+" else a - b if ch == "-" else a * b)
        if not out:
            out.append(int(expr))
        return tuple(out)

    return list(solve(expression))
