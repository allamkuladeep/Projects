from typing import List, Optional
from core.structures import ListNode, TreeNode
MOD = (1 << 61) - 1
BASE = 131
def rk_search(text: str, pattern: str) -> int:
    n, m = len(text), len(pattern)
    if m > n:
        return -1
    hp = ht = 0
    for i in range(m):
        hp = (hp * BASE + ord(pattern[i])) % MOD
        ht = (ht * BASE + ord(text[i])) % MOD
    high = pow(BASE, m - 1, MOD)
    for i in range(n - m + 1):
        if ht == hp and text[i:i + m] == pattern:
            return i
        if i + m < n:
            ht = ((ht - ord(text[i]) * high) * BASE + ord(text[i + m])) % MOD
    return -1
