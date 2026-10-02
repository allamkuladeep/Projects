from typing import List, Optional
from core.structures import ListNode, TreeNode


class IndexedMinHeap:
    def __init__(self) -> None:
        self.heap = []      # keys, in heap order
        self.pos = {}       # key -> index in self.heap
        self.pri = {}       # key -> priority

    def _less(self, i: int, j: int) -> bool:
        a, b = self.heap[i], self.heap[j]
        return (self.pri[a], a) < (self.pri[b], b)

    def _swap(self, i: int, j: int) -> None:
        h = self.heap
        h[i], h[j] = h[j], h[i]
        self.pos[h[i]] = i
        self.pos[h[j]] = j

    def _sift_up(self, i: int) -> None:
        while i > 0:
            parent = (i - 1) // 2
            if not self._less(i, parent):
                return
            self._swap(i, parent)
            i = parent

    def _sift_down(self, i: int) -> None:
        n = len(self.heap)
        while True:
            smallest = i
            for c in (2 * i + 1, 2 * i + 2):
                if c < n and self._less(c, smallest):
                    smallest = c
            if smallest == i:
                return
            self._swap(i, smallest)
            i = smallest

    def push(self, key: int, priority: int) -> None:
        self.pri[key] = priority
        self.pos[key] = len(self.heap)
        self.heap.append(key)
        self._sift_up(len(self.heap) - 1)

    def peek(self) -> Optional[List[int]]:
        if not self.heap:
            return None
        k = self.heap[0]
        return [k, self.pri[k]]

    def pop(self) -> Optional[List[int]]:
        if not self.heap:
            return None
        k = self.heap[0]
        self._swap(0, len(self.heap) - 1)
        self.heap.pop()
        del self.pos[k]
        p = self.pri.pop(k)
        if self.heap:
            self._sift_down(0)
        return [k, p]

    def decrease_key(self, key: int, priority: int) -> None:
        # TODO: store the new priority for key, then sift it up from its current index self.pos[key]
        raise NotImplementedError("TODO: decrease_key")

    def contains(self, key: int) -> bool:
        return key in self.pos
