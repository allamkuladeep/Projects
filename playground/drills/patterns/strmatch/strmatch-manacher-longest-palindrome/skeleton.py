from typing import List, Optional
from core.structures import ListNode, TreeNode
def longest_palindrome(s: str) -> int:
    if not s:
        return 0
    t = "^#" + "#".join(s) + "#$"
    p = [0] * len(t)
    c = r = 0
    for i in range(1, len(t) - 1):
        if i < r:
            p[i] = min(r - i, p[2 * c - i])
        while t[i + p[i] + 1] == t[i - p[i] - 1]:
            # TODO: grow the radius p[i] by one
            raise NotImplementedError("TODO: p[i] += 1")
        if i + p[i] > r:
            c, r = i, i + p[i]
    # TODO: a radius in t equals a palindrome length in s; return the largest one
    return 0
