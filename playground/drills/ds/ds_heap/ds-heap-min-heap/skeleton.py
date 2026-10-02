from typing import List, Optional
from core.structures import ListNode, TreeNode


class MinHeap:
    def __init__(self) -> None:
        self.a = []                     # a[0] is the minimum; children of i are 2i+1 and 2i+2

    def _sift_up(self, i: int) -> None:
        a = self.a
        while i > 0:
            parent = (i - 1) // 2
            # TODO: stop when a[parent] <= a[i]; otherwise swap a[i] with its parent and continue from the parent
            raise NotImplementedError("TODO: sift the new value up")

    def _sift_down(self, i: int) -> None:
        a, n = self.a, len(self.a)
        while True:
            smallest = i
            left, right = 2 * i + 1, 2 * i + 2
            # TODO: point `smallest` at the smaller child when that child is smaller than a[smallest]
            if smallest == i:
                return
            a[i], a[smallest] = a[smallest], a[i]
            i = smallest

    def push(self, val: int) -> None:
        self.a.append(val)
        self._sift_up(len(self.a) - 1)

    def pop(self) -> Optional[int]:
        a = self.a
        if not a:
            return None
        top = a[0]
        last = a.pop()
        if a:
            a[0] = last                 # move the last leaf to the root ...
            self._sift_down(0)          # ... and push it down to its place
        return top

    def peek(self) -> Optional[int]:
        return self.a[0] if self.a else None

    def size(self) -> int:
        return len(self.a)
