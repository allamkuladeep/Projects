from typing import List, Optional
from core.structures import ListNode, TreeNode
def reverse_int(x: int) -> int:
    sign = -1 if x < 0 else 1
    x = abs(x)
    rev = 0
    while x:
        x, d = divmod(x, 10)
        # TODO: append digit d to the right end of rev
        pass
    rev *= sign
    # TODO: return 0 when rev is outside [-2^31, 2^31 - 1]
    return rev
