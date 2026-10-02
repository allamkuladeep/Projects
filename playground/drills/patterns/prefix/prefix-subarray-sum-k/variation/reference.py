from typing import List, Optional
from core.structures import ListNode, TreeNode
def subarrays_div_by_k(nums: List[int], k: int) -> int:
    seen = {0: 1}
    s = 0
    count = 0
    for x in nums:
        s = (s + x) % k
        count += seen.get(s, 0)
        seen[s] = seen.get(s, 0) + 1
    return count
