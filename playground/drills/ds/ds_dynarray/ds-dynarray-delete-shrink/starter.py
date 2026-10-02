from typing import List, Optional
from core.structures import ListNode, TreeNode


class DynArray:
    def __init__(self):
        """Empty array with capacity 1 and size 0."""
        pass

    def append(self, x: int) -> None:
        """Store x at the end, doubling the capacity when full."""
        pass

    def delete_at(self, i: int) -> Optional[int]:
        """Remove and return the item at i (0 <= i < size), shifting left; None if i is invalid. Then maybe shrink."""
        pass

    def pop(self) -> Optional[int]:
        """Remove and return the last item, None when empty. Then maybe shrink."""
        pass

    def get(self, i: int) -> Optional[int]:
        """Value at index i (0 <= i < size), else None."""
        pass

    def size(self) -> int:
        pass

    def capacity(self) -> int:
        pass
