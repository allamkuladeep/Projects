from typing import List, Optional
from core.structures import ListNode, TreeNode


class DynArray:
    def __init__(self):
        self._cap = 1
        self._n = 0
        self._data = [None] * self._cap

    def _resize(self, new_cap):
        new = [None] * new_cap
        new[:self._n] = self._data[:self._n]
        self._data = new
        self._cap = new_cap

    def _maybe_shrink(self):
        if self._cap > 1 and self._n <= self._cap // 4:
            self._resize(self._cap // 2)

    def append(self, x):
        if self._n == self._cap:
            self._resize(2 * self._cap)
        self._data[self._n] = x
        self._n += 1

    def delete_at(self, i):
        if not 0 <= i < self._n:
            return None
        val = self._data[i]
        self._data[i:self._n - 1] = self._data[i + 1:self._n]       # shift the suffix left
        self._n -= 1
        self._data[self._n] = None
        self._maybe_shrink()
        return val

    def pop(self):
        if self._n == 0:
            return None
        self._n -= 1
        val = self._data[self._n]
        self._data[self._n] = None
        self._maybe_shrink()
        return val

    def get(self, i):
        if 0 <= i < self._n:
            return self._data[i]
        return None

    def size(self):
        return self._n

    def capacity(self):
        return self._cap
