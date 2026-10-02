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
        # TODO: move data[i..n-1] one slot right (iterate j from n down to i+1: data[j] = data[j-1]),
        #       then store x at i and increase the size
        raise NotImplementedError("TODO: shift the suffix right and place x")

    def get(self, i):
        if 0 <= i < self._n:
            return self._data[i]
        return None

    def set(self, i, x):
        # TODO: overwrite data[i] when 0 <= i < size and report whether it happened
        return None

    def size(self):
        return self._n

    def capacity(self):
        return self._cap
