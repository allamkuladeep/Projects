from typing import List, Optional
from core.structures import ListNode, TreeNode

from bisect import bisect_left, bisect_right


def count_range_sum(nums: List[int], lower: int, upper: int) -> int:
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    vals = sorted(set(prefix))
    m = len(vals)
    tree = [0] * (m + 1)

    def below(i):                       # inserted prefixes with rank < i (ranks are 0-based)
        s = 0
        while i > 0:
            s += tree[i]
            i -= i & -i
        return s

    total = 0
    for p in prefix:
        lo = bisect_left(vals, p - upper)
        hi = bisect_right(vals, p - lower)
        total += below(hi) - below(lo)
        i = bisect_left(vals, p) + 1
        while i <= m:
            tree[i] += 1
            i += i & -i
    return total
