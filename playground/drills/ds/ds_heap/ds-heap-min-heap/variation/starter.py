from typing import List, Optional
from core.structures import ListNode, TreeNode


class MaxHeap:
    def __init__(self) -> None:
        """Empty heap stored in a plain list."""
        pass

    def push(self, val: int) -> None:
        """Add val, then sift it up while it is larger than its parent."""
        pass

    def pop(self) -> Optional[int]:
        """Remove and return the largest value, or None when empty."""
        pass

    def peek(self) -> Optional[int]:
        """Largest value without removing it, or None when empty."""
        pass

    def size(self) -> int:
        """Number of values in the heap."""
        pass
