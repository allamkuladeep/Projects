from typing import List, Optional
from core.structures import ListNode, TreeNode


class EvictingLRUCache:
    def __init__(self, capacity: int):
        """LRU cache holding at most `capacity` keys."""
        pass

    def get(self, key: int) -> int:
        """Value for key (mark most recent), or -1."""
        pass

    def put(self, key: int, value: int) -> List[int]:
        """Insert/overwrite key; return the evicted keys."""
        pass

    def resize(self, new_capacity: int) -> List[int]:
        """Change the capacity; return the keys evicted, in eviction order."""
        pass
