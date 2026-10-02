from typing import List, Optional
from core.structures import ListNode, TreeNode
def keep_at_most_k(nums: List[int], k: int) -> None:
    w = 0                           # nums[:w] is the finished prefix
    for x in nums:
        # TODO: keep x when fewer than k values are written yet, or when nums[w - k] != x
        keep = True
        if keep:
            nums[w] = x
            w += 1
    del nums[w:]
