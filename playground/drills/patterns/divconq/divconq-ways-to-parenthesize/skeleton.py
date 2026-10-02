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
                # TODO: combine every a in left with every b in right using ch, appending to out
                raise NotImplementedError("TODO: combine the two sides")
        if not out:
            out.append(int(expr))           # no operator: a plain number
        return tuple(out)

    return list(solve(expression))
