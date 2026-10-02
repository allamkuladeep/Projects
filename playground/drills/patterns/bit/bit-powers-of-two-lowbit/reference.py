from typing import List, Optional
from core.structures import ListNode, TreeNode
def power_decomposition(x: int) -> List[int]:
    out = []
    while x:
        low = x & -x
        out.append(low)
        x -= low
    return out
