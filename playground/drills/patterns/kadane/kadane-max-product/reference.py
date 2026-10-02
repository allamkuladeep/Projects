from typing import List, Optional
from core.structures import ListNode, TreeNode
def max_product(nums: List[int]) -> int:
    hi = lo = best = nums[0]
    for x in nums[1:]:
        cand = (x, hi * x, lo * x)
        hi, lo = max(cand), min(cand)
        best = max(best, hi)
    return best
