from typing import List, Optional
from core.structures import ListNode, TreeNode


class LFUCache:
    def __init__(self, capacity: int):
        """Cache holding at most `capacity` keys."""
        pass

    def get(self, key: int) -> int:
        """Value for key (counts as a use), or -1."""
        pass

    def put(self, key: int, value: int) -> None:
        """Insert or update key; when full, evict the least frequently used key (ties: least recent)."""
        pass
