from typing import List, Optional
from core.structures import ListNode, TreeNode


class SegmentTree:
    def __init__(self, nums: List[int]):
        self.n = len(nums)
        self.tree = [0] * (4 * self.n)       # node 1 = root over [0, n-1]; children 2k, 2k+1
        self._build(nums, 1, 0, self.n - 1)

    def _build(self, nums, node, lo, hi):
        if lo == hi:
            self.tree[node] = nums[lo]
            return
        mid = (lo + hi) // 2
        self._build(nums, 2 * node, lo, mid)
        self._build(nums, 2 * node + 1, mid + 1, hi)
        # TODO: an internal node stores the sum of its two children
        raise NotImplementedError("TODO: combine the children")

    def update(self, i: int, val: int) -> None:
        self._update(1, 0, self.n - 1, i, val)

    def _update(self, node, lo, hi, i, val):
        if lo == hi:
            self.tree[node] = val
            return
        mid = (lo + hi) // 2
        # TODO: recurse into the half that contains i, then recompute this node's sum
        raise NotImplementedError("TODO: descend and pull the sum back up")

    def query(self, l: int, r: int) -> int:
        return self._query(1, 0, self.n - 1, l, r)

    def _query(self, node, lo, hi, l, r):
        if r < lo or hi < l:
            return 0                          # no overlap
        # TODO: total overlap returns tree[node]; partial overlap sums both children
        raise NotImplementedError("TODO: handle total and partial overlap")
