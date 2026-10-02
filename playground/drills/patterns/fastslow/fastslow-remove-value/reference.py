from typing import List, Optional
from core.structures import ListNode, TreeNode
def remove_element(nums: List[int], val: int) -> None:
    w = 0
    for r in range(len(nums)):
        if nums[r] != val:
            nums[w] = nums[r]
            w += 1
    del nums[w:]
