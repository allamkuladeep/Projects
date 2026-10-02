from typing import List, Optional
from core.structures import ListNode, TreeNode

import bisect


class SortedSet:
    def __init__(self) -> None:
        pass

    def add(self, x: int) -> bool:
        pass

    def discard(self, x: int) -> bool:
        pass

    def contains(self, x: int) -> bool:
        pass

    def floor(self, x: int) -> Optional[int]:
        """Largest element <= x, or None."""
        pass

    def ceiling(self, x: int) -> Optional[int]:
        """Smallest element >= x, or None."""
        pass

    def rank(self, x: int) -> int:
        """Number of elements < x."""
        pass

    def count_range(self, lo: int, hi: int) -> int:
        """Number of elements in [lo, hi]."""
        pass
