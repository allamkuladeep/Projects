from typing import List, Optional
from core.structures import ListNode, TreeNode


class ChainingHashMap:
    def __init__(self, capacity: int):
        """Create `capacity` empty buckets (no dict / set allowed)."""
        pass

    def put(self, key: int, value: int) -> None:
        """Insert or overwrite key -> value in bucket key % capacity."""
        pass

    def get(self, key: int) -> int:
        """Value for key, or -1 if absent."""
        pass

    def remove(self, key: int) -> bool:
        """Delete key; True if it was present."""
        pass

    def size(self) -> int:
        """Number of stored keys."""
        pass

    def bucket_lengths(self) -> List[int]:
        """Chain length of each bucket 0..capacity-1."""
        pass
