from typing import List, Optional
from core.structures import ListNode, TreeNode


def is_match(s: str, p: str) -> bool:
    n, m = len(s), len(p)
    ok = [[False] * (m + 1) for _ in range(n + 1)]
    ok[0][0] = True
    for j in range(2, m + 1):
        if p[j - 1] == "*":
            ok[0][j] = ok[0][j - 2]
    for i in range(1, n + 1):
        c = s[i - 1]
        row, up = ok[i], ok[i - 1]
        for j in range(1, m + 1):
            pc = p[j - 1]
            if pc == "*":
                x = p[j - 2]
                row[j] = row[j - 2] or ((x == "." or x == c) and up[j])
            elif pc == "." or pc == c:
                row[j] = up[j - 1]
    return ok[n][m]
