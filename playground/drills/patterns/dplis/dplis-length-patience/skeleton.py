from typing import List, Optional
from core.structures import ListNode, TreeNode


import bisect


def lis_length(nums: List[int]) -> int:
    tails = []            # tails[k] = smallest tail of an increasing subsequence of length k + 1
    for x in nums:
        # TODO: i = first index with tails[i] >= x; overwrite tails[i] with x, or append when i == len(tails)
        raise NotImplementedError("TODO: place x into tails with a binary search")
    return len(tails)
