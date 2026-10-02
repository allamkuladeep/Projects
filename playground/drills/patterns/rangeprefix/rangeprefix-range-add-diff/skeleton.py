from typing import List, Optional
from core.structures import ListNode, TreeNode
def range_add(n: int, updates: List[List[int]]) -> List[int]:
    diff = [0] * (n + 1)
    for l, r, v in updates:
        # TODO: start the +v at l and cancel it just after r
        pass
    out = []
    run = 0
    for i in range(n):
        run += diff[i]
        out.append(run)
    return out
