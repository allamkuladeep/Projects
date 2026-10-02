from typing import List, Optional
from core.structures import ListNode, TreeNode
def _gcd(a: int, b: int) -> int:
    while b:
        # TODO: replace (a, b) with (b, a % b)
        raise NotImplementedError("TODO: one Euclid step")
    return a
def gcd_lcm(pairs: List[List[int]]) -> List[List[int]]:
    out = []
    for a, b in pairs:
        g = _gcd(a, b)
        # TODO: lcm = a // g * b
        out.append([g, 0])
    return out
