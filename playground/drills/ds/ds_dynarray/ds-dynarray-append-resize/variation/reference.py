from typing import List, Optional
from core.structures import ListNode, TreeNode


class GrowableArray:
    def __init__(self):
        self._cap = 1
        self._n = 0
        self._data = [None] * self._cap

    def _resize(self, new_cap):
        new = [None] * new_cap
        new[:self._n] = self._data[:self._n]
        self._data = new
        self._cap = new_cap

    def append(self, x):
        if self._n == self._cap:
            self._resize(self._cap + max(1, self._cap // 2))
        self._data[self._n] = x
        self._n += 1

    def reserve(self, n):
        if n > self._cap:
            self._resize(n)

    def get(self, i):
        if 0 <= i < self._n:
            return self._data[i]
        return None

    def size(self):
        return self._n

    def capacity(self):
        return self._cap
