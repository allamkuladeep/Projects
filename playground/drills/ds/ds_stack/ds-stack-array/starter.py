from typing import List, Optional
from core.structures import ListNode, TreeNode


class ArrayStack:
    def __init__(self, capacity: int):
        """Empty stack backed by a list of length capacity."""
        pass

    def push(self, x: int) -> bool:
        """Push x; False (no change) when full."""
        pass

    def pop(self) -> Optional[int]:
        """Remove and return the top item; None when empty."""
        pass

    def peek(self) -> Optional[int]:
        """Top item without removing it; None when empty."""
        pass

    def is_empty(self) -> bool:
        pass

    def is_full(self) -> bool:
        pass

    def size(self) -> int:
        pass
