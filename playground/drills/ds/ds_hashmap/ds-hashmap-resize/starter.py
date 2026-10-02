from typing import List, Optional
from core.structures import ListNode, TreeNode


class ResizingHashMap:
    def __init__(self):
        """Chaining hash map starting with 8 buckets (no dict / set allowed)."""
        pass

    def put(self, key: int, value: int) -> None:
        """Insert or overwrite; after a new insert, double + rehash when 4*size > 3*capacity."""
        pass

    def get(self, key: int) -> int:
        """Value for key, or -1."""
        pass

    def remove(self, key: int) -> bool:
        """Delete key; True if it was present."""
        pass

    def size(self) -> int:
        """Number of stored keys."""
        pass

    def capacity(self) -> int:
        """Current number of buckets."""
        pass

    def chain_length(self, key: int) -> int:
        """Number of pairs in the bucket key maps to."""
        pass
