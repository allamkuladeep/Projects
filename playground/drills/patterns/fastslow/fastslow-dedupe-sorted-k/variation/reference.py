from typing import List, Optional
from core.structures import ListNode, TreeNode
def dedupe_keep_first(nums: List[int]) -> None:
    seen = set()
    w = 0
    for x in nums:
        if x not in seen:
            seen.add(x)
            nums[w] = x
            w += 1
    del nums[w:]
