from typing import List, Optional
from core.structures import ListNode, TreeNode
def mod_inverse(a: int, m: int) -> int:
    old_r, r = a % m, m
    old_s, s = 1, 0
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        # TODO: update the coefficient pair (old_s, s) with the same quotient q
        pass
    if old_r != 1:
        return -1
    return old_s % m
