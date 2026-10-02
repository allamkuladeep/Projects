from typing import List, Optional
from core.structures import ListNode, TreeNode


class DynArray:
    def __init__(self):
        self._cap = 1
        self._n = 0
        self._data = [None] * self._cap      # fixed-size backing storage

    def _resize(self, new_cap):
        # TODO: allocate [None] * new_cap, copy the first self._n items into it, then swap it in
        raise NotImplementedError("TODO: grow the backing list")

    def append(self, x):
        if False:  # TODO: grow when the array is full (size == capacity) -> self._resize(2 * self._cap)
            self._resize(2 * self._cap)
        self._data[self._n] = x
        self._n += 1

    def get(self, i):
        if 0 <= i < self._n:
            return self._data[i]
        return None

    def size(self):
        return self._n

    def capacity(self):
        return self._cap
