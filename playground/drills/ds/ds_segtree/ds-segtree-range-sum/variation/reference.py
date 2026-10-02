from typing import List, Optional
from core.structures import ListNode, TreeNode

INF = float("inf")


class MinSegmentTree:
    def __init__(self, nums: List[int]):
        self.n = len(nums)
        self.tree = [INF] * (4 * self.n)
        self._build(nums, 1, 0, self.n - 1)

    def _build(self, nums, node, lo, hi):
        if lo == hi:
            self.tree[node] = nums[lo]
            return
        mid = (lo + hi) // 2
        self._build(nums, 2 * node, lo, mid)
        self._build(nums, 2 * node + 1, mid + 1, hi)
        self.tree[node] = min(self.tree[2 * node], self.tree[2 * node + 1])

    def update(self, i: int, val: int) -> None:
        node, lo, hi = 1, 0, self.n - 1
        path = []
        while lo != hi:
            path.append(node)
            mid = (lo + hi) // 2
            if i <= mid:
                node, hi = 2 * node, mid
            else:
                node, lo = 2 * node + 1, mid + 1
        t = self.tree
        t[node] = val
        for p in reversed(path):
            a, b = t[2 * p], t[2 * p + 1]
            t[p] = a if a < b else b

    def query_min(self, l: int, r: int) -> int:
        return self._query(1, 0, self.n - 1, l, r)

    def _query(self, node, lo, hi, l, r):
        if r < lo or hi < l:
            return INF
        if l <= lo and hi <= r:
            return self.tree[node]
        mid = (lo + hi) // 2
        return min(self._query(2 * node, lo, mid, l, r), self._query(2 * node + 1, mid + 1, hi, l, r))
