from typing import List, Optional
from core.structures import ListNode, TreeNode


def max_coins(nums: List[int]) -> int:
    v = [1] + nums + [1]
    n = len(v)
    best = [[0] * n for _ in range(n)]       # best[l][r]: open interval (l, r)
    for gap in range(2, n):
        for l in range(0, n - gap):
            r = l + gap
            for k in range(l + 1, r):
                # TODO: k is burst last inside (l, r): best[l][k] + best[k][r] + v[l] * v[k] * v[r]
                raise NotImplementedError("TODO: try k as the last balloon in (l, r)")
    return best[0][n - 1]
