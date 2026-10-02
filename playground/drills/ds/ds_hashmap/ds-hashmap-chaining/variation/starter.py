from typing import List, Optional
from core.structures import ListNode, TreeNode


class ChainingHashSet:
    def __init__(self, capacity: int):
        """Create `capacity` empty buckets (no dict / set allowed)."""
        pass

    def add(self, key: int) -> None:
        """Insert key into bucket key % capacity if absent."""
        pass

    def remove(self, key: int) -> bool:
        """Delete key; True if it was present."""
        pass

    def contains(self, key: int) -> bool:
        """True if key is stored."""
        pass

    def size(self) -> int:
        """Number of distinct keys."""
        pass
