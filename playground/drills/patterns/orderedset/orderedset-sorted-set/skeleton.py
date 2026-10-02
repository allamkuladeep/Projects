from typing import List, Optional
from core.structures import ListNode, TreeNode

import bisect


class SortedSet:
    def __init__(self) -> None:
        self.a = []

    def contains(self, x: int) -> bool:
        i = bisect.bisect_left(self.a, x)
        return i < len(self.a) and self.a[i] == x

    def add(self, x: int) -> bool:
        if self.contains(x):
            return False
        bisect.insort(self.a, x)
        return True

    def discard(self, x: int) -> bool:
        i = bisect.bisect_left(self.a, x)
        if i < len(self.a) and self.a[i] == x:
            self.a.pop(i)
            return True
        return False

    def floor(self, x: int) -> Optional[int]:
        # TODO: bisect_right gives the count of elements <= x; the floor is the last of them
        return None

    def ceiling(self, x: int) -> Optional[int]:
        # TODO: bisect_left gives the first index with a[i] >= x
        return None

    def rank(self, x: int) -> int:
        return bisect.bisect_left(self.a, x)

    def count_range(self, lo: int, hi: int) -> int:
        # TODO: elements <= hi minus elements < lo
        return 0
