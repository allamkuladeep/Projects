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
        i = bisect.bisect_right(self.a, x)
        return self.a[i - 1] if i > 0 else None

    def ceiling(self, x: int) -> Optional[int]:
        i = bisect.bisect_left(self.a, x)
        return self.a[i] if i < len(self.a) else None

    def rank(self, x: int) -> int:
        return bisect.bisect_left(self.a, x)

    def count_range(self, lo: int, hi: int) -> int:
        return bisect.bisect_right(self.a, hi) - bisect.bisect_left(self.a, lo)
