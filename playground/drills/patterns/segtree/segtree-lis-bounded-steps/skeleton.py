from typing import List, Optional
from core.structures import ListNode, TreeNode


def length_of_lis(nums: List[int], k: int) -> int:
    size = 1
    while size <= max(nums):
        size *= 2
    tree = [0] * (2 * size)                 # iterative segment tree for range max over values 0..size-1

    def update(pos, val):
        pos += size
        tree[pos] = max(tree[pos], val)
        pos //= 2
        while pos:
            tree[pos] = max(tree[2 * pos], tree[2 * pos + 1])
            pos //= 2

    def query(lo, hi):                      # max over values lo..hi inclusive (0 if empty)
        res = 0
        lo += size
        hi += size + 1
        while lo < hi:
            if lo & 1:
                res = max(res, tree[lo])
                lo += 1
            if hi & 1:
                hi -= 1
                res = max(res, tree[hi])
            lo //= 2
            hi //= 2
        return res

    best = 0
    for x in nums:
        # TODO: cur = 1 + best length ending at a value in [x - k, x - 1]; record it at x; track the answer
        raise NotImplementedError("TODO: range-max query, then point update")
    return best
