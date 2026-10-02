from typing import List, Optional
from core.structures import ListNode, TreeNode


def count_smaller(nums: List[int]) -> List[int]:
    rank = {v: i + 1 for i, v in enumerate(sorted(set(nums)))}     # values -> ranks 1..m
    m = len(rank)
    tree = [0] * (m + 1)                                            # Fenwick tree over ranks

    def add(i):
        while i <= m:
            tree[i] += 1
            i += i & -i

    def prefix(i):                                                  # how many inserted ranks are <= i
        s = 0
        while i > 0:
            s += tree[i]
            i -= i & -i
        return s

    counts = [0] * len(nums)
    for i in range(len(nums) - 1, -1, -1):
        r = rank[nums[i]]
        # TODO: counts[i] = inserted ranks strictly below r; then insert rank r
        raise NotImplementedError("TODO: query, then update")
    return counts
