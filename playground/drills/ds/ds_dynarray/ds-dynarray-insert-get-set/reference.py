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

    def append(self, x):
        if self._n == self._cap:
            self._resize(2 * self._cap)
        self._data[self._n] = x
        self._n += 1

    def insert(self, i, x):
        if not 0 <= i <= self._n:
            return False
        if self._n == self._cap:
            self._resize(2 * self._cap)
        self._data[i + 1:self._n + 1] = self._data[i:self._n]     # shift the suffix right
        self._data[i] = x
        self._n += 1
        return True

    def get(self, i):
        if 0 <= i < self._n:
            return self._data[i]
        return None

    def set(self, i, x):
        if 0 <= i < self._n:
            self._data[i] = x
            return True
        return False

    def size(self):
        return self._n

    def capacity(self):
        return self._cap
