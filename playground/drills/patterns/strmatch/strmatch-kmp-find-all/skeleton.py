from typing import List, Optional
from core.structures import ListNode, TreeNode
def _prefix(p: str) -> List[int]:
    pi = [0] * len(p)
    k = 0
    for i in range(1, len(p)):
        while k > 0 and p[i] != p[k]:
            k = pi[k - 1]
        if p[i] == p[k]:
            k += 1
        pi[i] = k
    return pi
def find_all(text: str, pattern: str) -> List[int]:
    pi = _prefix(pattern)
    m = len(pattern)
    res = []
    k = 0
    for i, ch in enumerate(text):
        while k > 0 and ch != pattern[k]:
            k = pi[k - 1]
        if ch == pattern[k]:
            k += 1
        if k == m:
            res.append(i - m + 1)
            # TODO: keep the longest border of the pattern as the new partial match (not 0)
            k = 0
    return res
