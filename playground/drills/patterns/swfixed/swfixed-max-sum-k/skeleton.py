from typing import List, Optional
from core.structures import ListNode, TreeNode
def max_sum_window(nums: List[int], k: int) -> int:
    s = sum(nums[:k])               # the first window
    best = s
    for r in range(k, len(nums)):
        # TODO: slide the window: add nums[r], remove nums[r - k], then update best
        pass
    return best
