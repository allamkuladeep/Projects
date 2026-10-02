from typing import List, Optional
from core.structures import ListNode, TreeNode


def is_match(s: str, p: str) -> bool:
    m = len(p)
    prev = [False] * (m + 1)
    prev[0] = True
    for j in range(1, m + 1):
        prev[j] = prev[j - 1] and p[j - 1] == "*"
    for i in range(1, len(s) + 1):
        cur = [False] * (m + 1)
        c = s[i - 1]
        for j in range(1, m + 1):
            pc = p[j - 1]
            if pc == "*":
                cur[j] = cur[j - 1] or prev[j]
            elif pc == "?" or pc == c:
                cur[j] = prev[j - 1]
        prev = cur
    return prev[m]
