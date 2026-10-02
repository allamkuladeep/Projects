from typing import List, Optional
from core.structures import ListNode, TreeNode


class DynArray:
    def __init__(self):
        """Empty array with capacity 1 and size 0."""
        pass

    def append(self, x: int) -> None:
        """Store x at the end, doubling the capacity first when the array is full."""
        pass

    def get(self, i: int) -> Optional[int]:
        """Value at index i (0 <= i < size), else None."""
        pass

    def size(self) -> int:
        """Number of stored items."""
        pass

    def capacity(self) -> int:
        """Length of the backing storage."""
        pass
