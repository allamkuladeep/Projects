from typing import List, Optional
from core.structures import ListNode, TreeNode


class LRUCache:
    def __init__(self, capacity: int):
        """Hash map + your own doubly linked list (no OrderedDict)."""
        pass

    def get(self, key: int) -> int:
        """Value for key (mark most recent), or -1."""
        pass

    def put(self, key: int, value: int) -> None:
        """Insert or update key (mark most recent); evict the LRU key when full."""
        pass

    def delete(self, key: int) -> bool:
        """Remove key; True if it was cached."""
        pass

    def keys(self) -> List[int]:
        """Cached keys from most to least recently used."""
        pass
