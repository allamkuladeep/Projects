from typing import List, Optional
from core.structures import ListNode, TreeNode


def longest_palindrome_subseq(s: str) -> int:
    n = len(s)
    prev = [0] * n                    # row i + 1 of best[i][j]
    for i in range(n - 1, -1, -1):
        cur = [0] * n
        cur[i] = 1
        for j in range(i + 1, n):
            # TODO: s[i] == s[j] -> prev[j-1] + 2; else max(prev[j], cur[j-1])
            raise NotImplementedError("TODO: fill best[i][j]")
        prev = cur
    return prev[n - 1]
