from typing import List, Optional
from core.structures import ListNode, TreeNode


class CircularQueue:
    def __init__(self, k: int):
        """Empty queue with room for k items (a list of length k, a head index and a count)."""
        pass

    def en_queue(self, x: int) -> bool:
        """Add x at the back; False when full."""
        pass

    def de_queue(self) -> bool:
        """Remove the front item; False when empty."""
        pass

    def front(self) -> int:
        """Front item, or -1 when empty."""
        pass

    def rear(self) -> int:
        """Back item, or -1 when empty."""
        pass

    def is_empty(self) -> bool:
        pass

    def is_full(self) -> bool:
        pass
