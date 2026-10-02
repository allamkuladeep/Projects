from typing import List, Optional
from core.structures import ListNode, TreeNode


class LFUCache:
    def __init__(self, capacity: int):
        """LFU cache with frequency buckets."""
        pass

    def get(self, key: int) -> int:
        """Value for key (counts as a use), or -1."""
        pass

    def put(self, key: int, value: int) -> None:
        """Insert or update key; evict LFU (ties: LRU) when full."""
        pass

    def freq(self, key: int) -> int:
        """Use count of key, or 0 if not cached (not a use)."""
        pass

    def min_freq(self) -> int:
        """Smallest use count among cached keys, or 0 if empty."""
        pass
