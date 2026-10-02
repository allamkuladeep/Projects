from typing import List, Optional
from core.structures import ListNode, TreeNode


def find_duplicate(nums: List[int]) -> int:
    slow = fast = 0
    while True:                         # phase 1: meet somewhere inside the cycle
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    slow = 0
    while slow != fast:                 # phase 2: both step by one to the entry
        slow = nums[slow]
        fast = nums[fast]
    return slow
