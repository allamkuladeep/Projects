from typing import List, Optional
from core.structures import ListNode, TreeNode
def submasks(mask: int) -> List[int]:
    out = []
    s = mask
    while True:
        out.append(s)
        if s == 0:
            break
        s = (s - 1) & mask
    return out
