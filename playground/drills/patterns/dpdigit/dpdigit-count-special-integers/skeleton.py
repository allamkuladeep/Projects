from typing import List, Optional
from core.structures import ListNode, TreeNode


from functools import lru_cache


def count_special_numbers(n: int) -> int:
    digits = [int(c) for c in str(n)]

    @lru_cache(maxsize=None)
    def go(pos, tight, started, mask):
        if pos == len(digits):
            return 1 if started else 0
        limit = digits[pos] if tight else 9
        total = 0
        for d in range(limit + 1):
            if not started and d == 0:
                total += go(pos + 1, tight and d == limit, False, mask)   # still a leading zero
                continue
            # TODO: skip d if it is in mask, else recurse with mask | 1 << d (started becomes True)
            raise NotImplementedError("TODO: place digit d after the prefix")
        return total

    return go(0, True, False, 0)
