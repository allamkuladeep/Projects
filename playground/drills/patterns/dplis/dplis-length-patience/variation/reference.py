from typing import List, Optional
from core.structures import ListNode, TreeNode


import bisect


def lnds_length(nums: List[int]) -> int:
    tails = []
    for x in nums:
        i = bisect.bisect_right(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)
