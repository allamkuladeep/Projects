from typing import List, Optional
from core.structures import ListNode, TreeNode


def count_smaller(nums: List[int]) -> List[int]:
    rank = {v: i + 1 for i, v in enumerate(sorted(set(nums)))}
    m = len(rank)
    tree = [0] * (m + 1)
    counts = [0] * len(nums)
    for i in range(len(nums) - 1, -1, -1):
        r = rank[nums[i]]
        s, j = 0, r - 1
        while j > 0:
            s += tree[j]
            j -= j & -j
        counts[i] = s
        j = r
        while j <= m:
            tree[j] += 1
            j += j & -j
    return counts
