from typing import List, Optional
from core.structures import ListNode, TreeNode
def _gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a
def gcd_lcm(pairs: List[List[int]]) -> List[List[int]]:
    out = []
    for a, b in pairs:
        g = _gcd(a, b)
        out.append([g, a // g * b])
    return out
