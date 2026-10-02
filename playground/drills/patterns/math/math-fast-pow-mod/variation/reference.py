from typing import List, Optional
from core.structures import ListNode, TreeNode
MOD = 1_000_000_007
def _mul(a, b):
    return [[(a[0][0] * b[0][0] + a[0][1] * b[1][0]) % MOD, (a[0][0] * b[0][1] + a[0][1] * b[1][1]) % MOD],
            [(a[1][0] * b[0][0] + a[1][1] * b[1][0]) % MOD, (a[1][0] * b[0][1] + a[1][1] * b[1][1]) % MOD]]
def fib_mod(n: int) -> int:
    result = [[1, 0], [0, 1]]
    m = [[1, 1], [1, 0]]
    while n > 0:
        if n & 1:
            result = _mul(result, m)
        m = _mul(m, m)
        n >>= 1
    return result[0][1]
