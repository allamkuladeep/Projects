from typing import List, Optional
from core.structures import ListNode, TreeNode


def is_match(s: str, p: str) -> bool:
    n, m = len(s), len(p)
    ok = [[False] * (m + 1) for _ in range(n + 1)]
    ok[0][0] = True
    for j in range(2, m + 1):
        if p[j - 1] == "*":
            ok[0][j] = ok[0][j - 2]          # 'x*' can vanish
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            pc = p[j - 1]
            if pc == "*":
                # TODO: skip the pair (ok[i][j-2]) or consume s[i-1] when it matches p[j-2] (ok[i-1][j])
                raise NotImplementedError("TODO: handle the 'x*' transition")
            elif pc == "." or pc == s[i - 1]:
                ok[i][j] = ok[i - 1][j - 1]
    return ok[n][m]
