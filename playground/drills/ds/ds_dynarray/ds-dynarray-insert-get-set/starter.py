from typing import List, Optional
from core.structures import ListNode, TreeNode


class DynArray:
    def __init__(self):
        """Empty array with capacity 1 and size 0."""
        pass

    def append(self, x: int) -> None:
        """Store x at the end, doubling the capacity when full."""
        pass

    def insert(self, i: int, x: int) -> bool:
        """Insert x at index i (0 <= i <= size), shifting the rest right. False if i is invalid."""
        pass

    def get(self, i: int) -> Optional[int]:
        """Value at index i (0 <= i < size), else None."""
        pass

    def set(self, i: int, x: int) -> bool:
        """Overwrite index i (0 <= i < size). False if i is invalid."""
        pass

    def size(self) -> int:
        pass

    def capacity(self) -> int:
        pass
