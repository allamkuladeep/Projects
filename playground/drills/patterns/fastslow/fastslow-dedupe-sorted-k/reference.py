from typing import List, Optional
from core.structures import ListNode, TreeNode
def keep_at_most_k(nums: List[int], k: int) -> None:
    w = 0
    for x in nums:
        if w < k or nums[w - k] != x:
            nums[w] = x
            w += 1
    del nums[w:]
