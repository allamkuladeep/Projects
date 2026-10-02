from typing import List, Optional
from core.structures import ListNode, TreeNode


import bisect


def max_envelopes(envelopes: List[List[int]]) -> int:
    # TODO: the sort key decides correctness for equal widths (this placeholder key is wrong)
    order = sorted(envelopes, key=lambda e: (e[0], e[1]))
    tails = []
    for _, h in order:
        # TODO: LIS step on heights: overwrite the first tail >= h, or append
        raise NotImplementedError("TODO: place h into tails with a binary search")
    return len(tails)
