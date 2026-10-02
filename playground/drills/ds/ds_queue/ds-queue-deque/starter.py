from typing import List, Optional
from core.structures import ListNode, TreeNode


class CircularDeque:
    def __init__(self, k: int):
        """Empty deque with room for k items."""
        pass

    def insert_front(self, x: int) -> bool:
        """Add x at the front; False when full."""
        pass

    def insert_last(self, x: int) -> bool:
        """Add x at the back; False when full."""
        pass

    def delete_front(self) -> bool:
        """Remove the front item; False when empty."""
        pass

    def delete_last(self) -> bool:
        """Remove the back item; False when empty."""
        pass

    def get_front(self) -> int:
        """Front item, or -1 when empty."""
        pass

    def get_rear(self) -> int:
        """Back item, or -1 when empty."""
        pass

    def is_empty(self) -> bool:
        pass

    def is_full(self) -> bool:
        pass
