from typing import List, Optional
from core.structures import ListNode, TreeNode


def rob(nums: List[int]) -> int:
    take, skip = 0, 0   # best total so far if the previous house was robbed / was not robbed
    for x in nums:
        # TODO: robbing x requires the previous house skipped; skipping x keeps the better old state
        raise NotImplementedError("TODO: compute the new take and skip for house x")
    return max(take, skip)
