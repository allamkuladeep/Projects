from typing import List, Optional
from core.structures import ListNode, TreeNode


from functools import lru_cache


def count_digit_one(n: int) -> int:
    digits = [int(c) for c in str(n)]

    @lru_cache(maxsize=None)
    def go(pos, tight, ones):
        """Total ones over all completions of the prefix chosen so far."""
        if pos == len(digits):
            return ones
        limit = digits[pos] if tight else 9
        total = 0
        for d in range(limit + 1):
            # TODO: recurse to pos + 1; tight stays only if d == limit; ones grows when d == 1
            raise NotImplementedError("TODO: add the completions that place digit d here")
        return total

    return go(0, True, 0)
