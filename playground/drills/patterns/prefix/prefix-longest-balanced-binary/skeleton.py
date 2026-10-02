from typing import List, Optional
from core.structures import ListNode, TreeNode
def find_max_length(nums: List[int]) -> int:
    first = {0: -1}         # balance -> first index where it appeared (empty prefix at -1)
    bal = 0
    best = 0
    for i, x in enumerate(nums):
        bal += 1 if x == 1 else -1
        if bal in first:
            best = max(best, i - first[bal])
        else:
            # TODO: remember that this balance first appeared at index i
            pass
    return best
