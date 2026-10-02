from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_cut(s: str) -> int:
    n = len(s)
    cuts = [k - 1 for k in range(n + 1)]
    for center in range(2 * n - 1):
        l = center // 2
        r = l + center % 2
        while l >= 0 and r < n and s[l] == s[r]:
            c = cuts[l] + 1
            if c < cuts[r + 1]:
                cuts[r + 1] = c
            l -= 1
            r += 1
    return cuts[n]
