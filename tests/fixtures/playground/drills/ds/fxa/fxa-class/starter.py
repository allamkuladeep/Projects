from typing import List, Optional
from core.structures import ListNode, TreeNode


class KeyCounter:
    def __init__(self):
        pass

    def add(self, key: str) -> None:
        """Increment the count of key."""
        pass

    def get(self, key: str) -> int:
        """Count of key (0 if missing)."""
        pass

    def discard(self, key: str) -> bool:
        """Decrement key; True if its count was positive."""
        pass
