from typing import List, Optional
from core.structures import ListNode, TreeNode


def longest_palindrome(s: str) -> str:
    n = len(s)
    best_len, best_start = 0, 0
    for center in range(2 * n - 1):
        l = center // 2
        r = l + center % 2
        while l >= 0 and r < n and s[l] == s[r]:
            l -= 1
            r += 1
        length = r - l - 1
        if length > best_len:
            best_len, best_start = length, l + 1
    return s[best_start:best_start + best_len]
