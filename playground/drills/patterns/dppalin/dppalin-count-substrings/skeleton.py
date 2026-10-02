from typing import List, Optional
from core.structures import ListNode, TreeNode


def count_substrings(s: str) -> int:
    n = len(s)
    total = 0
    for center in range(2 * n - 1):
        l = center // 2
        r = l + center % 2            # odd centres: l == r; even centres: r == l + 1
        while l >= 0 and r < n and s[l] == s[r]:
            # TODO: s[l..r] is a palindrome -- count it
            raise NotImplementedError("TODO: count this palindrome")
            l -= 1
            r += 1
    return total
