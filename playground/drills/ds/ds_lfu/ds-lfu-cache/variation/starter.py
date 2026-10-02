from typing import List, Optional
from core.structures import ListNode, TreeNode


class DeletableLFUCache:
    def __init__(self, capacity: int):
        """LFU cache holding at most `capacity` keys."""
        pass

    def get(self, key: int) -> int:
        """Value for key (counts as a use), or -1."""
        pass

    def put(self, key: int, value: int) -> None:
        """Insert or update key; evict LFU (ties: LRU) when full."""
        pass

    def delete(self, key: int) -> bool:
        """Remove key; True if it was cached."""
        pass
