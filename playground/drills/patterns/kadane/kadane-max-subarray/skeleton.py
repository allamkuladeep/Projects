from typing import List, Optional
from core.structures import ListNode, TreeNode
def max_subarray(nums: List[int]) -> int:
    cur = best = nums[0]    # best sum ending here / best overall
    for x in nums[1:]:
        # TODO: cur = best sum of a subarray ending at x (extend cur, or start fresh at x)
        cur = x
        best = max(best, cur)
    return best
