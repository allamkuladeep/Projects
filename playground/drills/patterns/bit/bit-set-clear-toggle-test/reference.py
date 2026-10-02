from typing import List, Optional
from core.structures import ListNode, TreeNode
def bit_ops(x: int, ops: List[List]) -> List[int]:
    out = []
    for name, i in ops:
        mask = 1 << i
        if name == "set":
            x |= mask
            out.append(x)
        elif name == "clear":
            x &= ~mask
            out.append(x)
        elif name == "toggle":
            x ^= mask
            out.append(x)
        else:
            out.append((x >> i) & 1)
    return out
