from typing import List, Optional
from core.structures import ListNode, TreeNode


from functools import lru_cache


def count_digit(n: int, d: int) -> int:
    digits = [int(c) for c in str(n)]

    @lru_cache(maxsize=None)
    def go(pos, tight, started, cnt):
        if pos == len(digits):
            return cnt if started else 0
        limit = digits[pos] if tight else 9
        total = 0
        for x in range(limit + 1):
            now = started or x != 0
            total += go(pos + 1, tight and x == limit, now, cnt + (now and x == d))
        return total

    return go(0, True, False, 0)
