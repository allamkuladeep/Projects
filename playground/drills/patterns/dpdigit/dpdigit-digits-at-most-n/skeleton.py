from typing import List, Optional
from core.structures import ListNode, TreeNode


def at_most_n_given_digit_set(digits: List[str], n: int) -> int:
    s = str(n)
    D, k = len(s), len(digits)
    total = sum(k ** length for length in range(1, D))     # every shorter number fits
    for pos, ch in enumerate(s):                            # same length: stay tight on n
        # TODO: add (allowed digits < ch) * k ** (D - pos - 1); stop with no further count if ch is not allowed
        raise NotImplementedError("TODO: count the numbers that drop below n at this position")
    return total + 1                                        # n itself is writable
