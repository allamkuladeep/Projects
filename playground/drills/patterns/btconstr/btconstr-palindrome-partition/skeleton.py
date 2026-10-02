from typing import List, Optional
from core.structures import ListNode, TreeNode


def partition(s: str) -> List[List[str]]:
    res, path = [], []

    def backtrack(start):
        if start == len(s):
            res.append(path[:])
            return
        for end in range(start + 1, len(s) + 1):
            piece = s[start:end]
            # TODO: only cut here if piece is a palindrome -- replace True with that test
            if True:
                path.append(piece)
                backtrack(end)
                path.pop()

    backtrack(0)
    return res
