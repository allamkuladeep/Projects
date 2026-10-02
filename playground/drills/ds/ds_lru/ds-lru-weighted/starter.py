from typing import List, Optional
from core.structures import ListNode, TreeNode


class WeightedLRUCache:
    def __init__(self, capacity: int):
        """Cache whose total weight never exceeds capacity."""
        pass

    def get(self, key: int) -> int:
        """Value for key (mark most recent), or -1."""
        pass

    def put(self, key: int, value: int, weight: int) -> None:
        """Insert/overwrite key with value and weight, then evict LRU keys while over capacity."""
        pass

    def total_weight(self) -> int:
        """Sum of cached weights."""
        pass

    def size(self) -> int:
        """Number of cached keys."""
        pass
