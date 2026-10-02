from typing import List, Optional
from core.structures import ListNode, TreeNode


class MaxHeap:
    def __init__(self) -> None:
        self.a = []

    def _sift_up(self, i: int) -> None:
        a = self.a
        while i > 0:
            parent = (i - 1) // 2
            if a[parent] >= a[i]:
                return
            a[i], a[parent] = a[parent], a[i]
            i = parent

    def _sift_down(self, i: int) -> None:
        a, n = self.a, len(self.a)
        while True:
            largest = i
            left, right = 2 * i + 1, 2 * i + 2
            if left < n and a[left] > a[largest]:
                largest = left
            if right < n and a[right] > a[largest]:
                largest = right
            if largest == i:
                return
            a[i], a[largest] = a[largest], a[i]
            i = largest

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
            a[0] = last
            self._sift_down(0)
        return top

    def peek(self) -> Optional[int]:
        return self.a[0] if self.a else None

    def size(self) -> int:
        return len(self.a)
