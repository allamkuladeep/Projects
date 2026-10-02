from typing import List, Optional
from core.structures import ListNode, TreeNode
def prefix_function(s: str) -> List[int]:
    n = len(s)
    pi = [0] * n
    k = 0
    for i in range(1, n):
        while k > 0 and s[i] != s[k]:
            k = pi[k - 1]
        if s[i] == s[k]:
            k += 1
        pi[i] = k
    return pi
