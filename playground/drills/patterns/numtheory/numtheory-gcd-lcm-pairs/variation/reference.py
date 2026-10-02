from typing import List, Optional
from core.structures import ListNode, TreeNode
def _gcd(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a
def add_fractions(fracs: List[List[int]]) -> List[int]:
    p, q = 0, 1
    for a, b in fracs:
        p, q = p * b + a * q, q * b
        g = _gcd(p, q)
        p, q = p // g, q // g
    return [p, q]
