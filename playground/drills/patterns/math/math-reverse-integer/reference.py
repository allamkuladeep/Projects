from typing import List, Optional
from core.structures import ListNode, TreeNode
def reverse_int(x: int) -> int:
    sign = -1 if x < 0 else 1
    x = abs(x)
    rev = 0
    while x:
        x, d = divmod(x, 10)
        rev = rev * 10 + d
    rev *= sign
    if rev < -2**31 or rev > 2**31 - 1:
        return 0
    return rev
