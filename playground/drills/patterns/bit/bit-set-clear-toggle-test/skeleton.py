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
            # TODO: clear bit i by AND-ing with the inverted mask, then record x
            raise NotImplementedError("TODO: clear bit i")
        elif name == "toggle":
            # TODO: flip bit i, then record x
            raise NotImplementedError("TODO: toggle bit i")
        else:
            # TODO: record 1 if bit i of x is set, else 0 (x is unchanged)
            raise NotImplementedError("TODO: test bit i")
    return out
