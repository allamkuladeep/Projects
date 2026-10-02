from typing import List, Optional
from core.structures import ListNode, TreeNode


def longest_palindrome_subseq(s: str) -> int:
    n = len(s)
    prev = [0] * n
    for i in range(n - 1, -1, -1):
        cur = [0] * n
        cur[i] = 1
        c = s[i]
        for j in range(i + 1, n):
            if c == s[j]:
                cur[j] = prev[j - 1] + 2
            else:
                a, b = prev[j], cur[j - 1]
                cur[j] = a if a > b else b
        prev = cur
    return prev[n - 1]
