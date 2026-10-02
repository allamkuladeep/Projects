from typing import List, Optional
from core.structures import ListNode, TreeNode
def total_hamming(nums: List[int]) -> int:
    n = len(nums)
    total = 0
    for b in range(30):
        c = sum((x >> b) & 1 for x in nums)
        total += c * (n - c)
    return total
