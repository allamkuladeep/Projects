from typing import List, Optional
from core.structures import ListNode, TreeNode


def at_most_n_given_digit_set(digits: List[str], n: int) -> int:
    s = str(n)
    D, k = len(s), len(digits)
    total = sum(k ** length for length in range(1, D))
    for pos, ch in enumerate(s):
        smaller = sum(1 for d in digits if d < ch)
        total += smaller * k ** (D - pos - 1)
        if ch not in digits:
            return total
    return total + 1
