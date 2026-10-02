from typing import List, Optional
from core.structures import ListNode, TreeNode
def max_product(nums: List[int]) -> int:
    hi = lo = best = nums[0]    # max / min product ending here, best overall
    for x in nums[1:]:
        # TODO: a negative x swaps roles -- compute the new hi AND lo from (x, hi * x, lo * x)
        hi = max(x, hi * x)
        best = max(best, hi)
    return best
