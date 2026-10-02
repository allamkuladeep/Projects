from typing import List, Optional
from core.structures import ListNode, TreeNode


def count_inversions(nums: List[int]) -> int:
    ranks = {v: r for r, v in enumerate(sorted(set(nums)), 1)}
    k = len(ranks)
    tree = [0] * (k + 1)
    inv = 0
    for seen, x in enumerate(nums):
        j = ranks[x]
        le = 0                       # earlier elements <= x
        while j > 0:
            le += tree[j]
            j -= j & -j
        inv += seen - le
        j = ranks[x]
        while j <= k:
            tree[j] += 1
            j += j & -j
    return inv
