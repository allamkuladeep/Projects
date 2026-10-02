from typing import List, Optional
from core.structures import ListNode, TreeNode
MOD = 1_000_000_007
def ncr_mod(queries: List[List[int]]) -> List[int]:
    N = max((n for n, _ in queries), default=0)
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (N + 1)
    inv_fact[N] = pow(fact[N], MOD - 2, MOD)
    for i in range(N, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD
    out = []
    for n, r in queries:
        if r < 0 or r > n:
            out.append(0)
        else:
            out.append(fact[n] * inv_fact[r] % MOD * inv_fact[n - r] % MOD)
    return out
