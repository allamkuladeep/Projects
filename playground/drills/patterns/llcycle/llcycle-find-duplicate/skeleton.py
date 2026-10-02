from typing import List, Optional
from core.structures import ListNode, TreeNode


def find_duplicate(nums: List[int]) -> int:
    slow = fast = 0
    while True:                         # phase 1: meet somewhere inside the cycle
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    # TODO: phase 2 -- restart one pointer at index 0, step both by one until they meet;
    #       the meeting index is the duplicate value
    raise NotImplementedError("TODO: find the cycle entry")
