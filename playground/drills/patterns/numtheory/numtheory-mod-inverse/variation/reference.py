from typing import List, Optional
from core.structures import ListNode, TreeNode
def inverse_table(n: int, p: int) -> List[int]:
    inv = [0, 1] + [0] * (n - 1)
    for i in range(2, n + 1):
        inv[i] = (p - (p // i) * inv[p % i] % p) % p
    return inv[1:n + 1]
