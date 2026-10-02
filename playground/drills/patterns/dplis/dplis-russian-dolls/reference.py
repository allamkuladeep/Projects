from typing import List, Optional
from core.structures import ListNode, TreeNode


import bisect


def max_envelopes(envelopes: List[List[int]]) -> int:
    order = sorted(envelopes, key=lambda e: (e[0], -e[1]))
    tails = []
    for _, h in order:
        i = bisect.bisect_left(tails, h)
        if i == len(tails):
            tails.append(h)
        else:
            tails[i] = h
    return len(tails)
