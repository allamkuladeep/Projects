from typing import List, Optional
from core.structures import ListNode, TreeNode


class TieBreakLFU:
    def __init__(self, capacity: int):
        """LFU cache whose frequency buckets are LRU-ordered."""
        pass

    def get(self, key: int) -> int:
        """Value for key (counts as a use), or -1."""
        pass

    def put(self, key: int, value: int) -> int:
        """Insert or update key; return the evicted key or -1."""
        pass

    def bucket(self, f: int) -> List[int]:
        """Keys with count exactly f, least to most recent."""
        pass
