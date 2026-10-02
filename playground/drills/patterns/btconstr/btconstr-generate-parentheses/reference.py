from typing import List, Optional
from core.structures import ListNode, TreeNode


def generate_parenthesis(n: int) -> List[str]:
    res, path = [], []

    def backtrack(open_, close):
        if len(path) == 2 * n:
            res.append("".join(path))
            return
        if open_ < n:
            path.append("(")
            backtrack(open_ + 1, close)
            path.pop()
        if close < open_:
            path.append(")")
            backtrack(open_, close + 1)
            path.pop()

    backtrack(0, 0)
    return res
