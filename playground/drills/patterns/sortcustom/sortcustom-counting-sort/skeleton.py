from typing import List, Optional
from core.structures import ListNode, TreeNode
LO, HI = -1000, 1000
def counting_sort(nums: List[int]) -> List[int]:
    count = [0] * (HI - LO + 1)
    for x in nums:
        count[x - LO] += 1
    out = []
    for slot, c in enumerate(count):
        # TODO: emit the value slot + LO exactly c times
        pass
    return out
