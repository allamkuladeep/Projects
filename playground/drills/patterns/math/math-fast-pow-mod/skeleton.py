from typing import List, Optional
from core.structures import ListNode, TreeNode
def pow_mod(base: int, exp: int, mod: int) -> int:
    result = 1 % mod
    base %= mod
    while exp > 0:
        if exp & 1:
            # TODO: multiply result by the current base^(2^k), reduced mod mod
            pass
        # TODO: square base (mod mod) for the next bit
        exp >>= 1
    return result
