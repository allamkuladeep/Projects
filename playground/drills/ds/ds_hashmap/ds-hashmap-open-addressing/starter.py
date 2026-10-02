from typing import List, Optional
from core.structures import ListNode, TreeNode


class LinearProbingMap:
    def __init__(self, capacity: int):
        """Flat table of `capacity` slots; linear probing from key % capacity."""
        pass

    def put(self, key: int, value: int) -> bool:
        """Overwrite or insert (first non-live slot on the probe path); False if the table is full."""
        pass

    def get(self, key: int) -> int:
        """Value for key, or -1."""
        pass

    def remove(self, key: int) -> bool:
        """Replace the key's slot with a tombstone; True if it was present."""
        pass

    def slot_of(self, key: int) -> int:
        """Slot index holding key, or -1."""
        pass

    def size(self) -> int:
        """Number of live keys."""
        pass
