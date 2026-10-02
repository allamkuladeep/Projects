from typing import List, Optional
from core.structures import ListNode, TreeNode


from functools import lru_cache


def count_digit_one(n: int) -> int:
    digits = [int(c) for c in str(n)]

    @lru_cache(maxsize=None)
    def go(pos, tight, ones):
        if pos == len(digits):
            return ones
        limit = digits[pos] if tight else 9
        total = 0
        for d in range(limit + 1):
            total += go(pos + 1, tight and d == limit, ones + (d == 1))
        return total

    return go(0, True, 0)
