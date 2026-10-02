from typing import List, Optional
from core.structures import ListNode, TreeNode


class GrowableArray:
    def __init__(self):
        """Empty array with capacity 1 and size 0."""
        pass

    def append(self, x: int) -> None:
        """Store x at the end; when full, grow capacity to capacity + max(1, capacity // 2) first."""
        pass

    def reserve(self, n: int) -> None:
        """If n > capacity, resize the storage to exactly n."""
        pass

    def get(self, i: int) -> Optional[int]:
        """Value at index i (0 <= i < size), else None."""
        pass

    def size(self) -> int:
        pass

    def capacity(self) -> int:
        pass
