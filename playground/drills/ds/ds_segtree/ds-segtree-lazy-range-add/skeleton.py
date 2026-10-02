from typing import List, Optional
from core.structures import ListNode, TreeNode


class LazySegmentTree:
    def __init__(self, nums: List[int]):
        self.n = len(nums)
        self.sum = [0] * (4 * self.n)
        self.lazy = [0] * (4 * self.n)       # pending add for every element under the node
        self._build(nums, 1, 0, self.n - 1)

    def _build(self, nums, node, lo, hi):
        if lo == hi:
            self.sum[node] = nums[lo]
            return
        mid = (lo + hi) // 2
        self._build(nums, 2 * node, lo, mid)
        self._build(nums, 2 * node + 1, mid + 1, hi)
        self.sum[node] = self.sum[2 * node] + self.sum[2 * node + 1]

    def _apply(self, node, lo, hi, delta):
        # TODO: add delta to every element under node: grow sum[node] by delta * length, remember it in lazy[node]
        raise NotImplementedError("TODO: apply a pending add to a whole node")

    def _push(self, node, lo, hi):
        d = self.lazy[node]
        if d:
            mid = (lo + hi) // 2
            # TODO: hand the pending add down to both children, then clear lazy[node]
            raise NotImplementedError("TODO: push the lazy tag down")

    def range_add(self, l: int, r: int, delta: int) -> None:
        self._add(1, 0, self.n - 1, l, r, delta)

    def _add(self, node, lo, hi, l, r, delta):
        if r < lo or hi < l:
            return
        if l <= lo and hi <= r:
            self._apply(node, lo, hi, delta)
            return
        self._push(node, lo, hi)
        mid = (lo + hi) // 2
        self._add(2 * node, lo, mid, l, r, delta)
        self._add(2 * node + 1, mid + 1, hi, l, r, delta)
        self.sum[node] = self.sum[2 * node] + self.sum[2 * node + 1]

    def range_sum(self, l: int, r: int) -> int:
        return self._sum(1, 0, self.n - 1, l, r)

    def _sum(self, node, lo, hi, l, r):
        if r < lo or hi < l:
            return 0
        if l <= lo and hi <= r:
            return self.sum[node]
        self._push(node, lo, hi)
        mid = (lo + hi) // 2
        return self._sum(2 * node, lo, mid, l, r) + self._sum(2 * node + 1, mid + 1, hi, l, r)
