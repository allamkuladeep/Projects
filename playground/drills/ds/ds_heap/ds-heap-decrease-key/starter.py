from typing import List, Optional
from core.structures import ListNode, TreeNode


class IndexedMinHeap:
    def __init__(self) -> None:
        """Empty heap plus a key -> index position map."""
        pass

    def push(self, key: int, priority: int) -> None:
        """Insert a key that is not currently in the heap."""
        pass

    def pop(self) -> Optional[List[int]]:
        """Remove and return [key, priority] with the smallest (priority, key), or None when empty."""
        pass

    def peek(self) -> Optional[List[int]]:
        """[key, priority] of the minimum without removing it, or None when empty."""
        pass

    def decrease_key(self, key: int, priority: int) -> None:
        """Lower the priority of a key that is in the heap and restore heap order."""
        pass

    def contains(self, key: int) -> bool:
        """True when key is currently in the heap."""
        pass
