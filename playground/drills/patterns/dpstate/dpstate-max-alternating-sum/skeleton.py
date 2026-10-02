from typing import List, Optional
from core.structures import ListNode, TreeNode


def max_alternating_sum(nums: List[int]) -> int:
    odd, even = float("-inf"), 0      # odd: last pick was added; even: empty or last pick subtracted
    for x in nums:
        # TODO: new odd = max(odd, even + x); new even = max(even, odd - x)
        raise NotImplementedError("TODO: advance both states with x")
    return int(odd)
