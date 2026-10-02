from typing import List, Optional
from core.structures import ListNode, TreeNode


def max_coins(nums: List[int]) -> int:
    v = [1] + nums + [1]
    n = len(v)
    best = [[0] * n for _ in range(n)]
    for gap in range(2, n):
        for l in range(0, n - gap):
            r = l + gap
            vlr = v[l] * v[r]
            bl = best[l]
            b = 0
            for k in range(l + 1, r):
                t = bl[k] + best[k][r] + vlr * v[k]
                if t > b:
                    b = t
            bl[r] = b
    return best[0][n - 1]
