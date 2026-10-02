from typing import List, Optional
from core.structures import ListNode, TreeNode
def count_pairs_with_sum(nums: List[int], target: int) -> int:
    seen = {}
    count = 0
    for x in nums:
        count += seen.get(target - x, 0)
        seen[x] = seen.get(x, 0) + 1
    return count
