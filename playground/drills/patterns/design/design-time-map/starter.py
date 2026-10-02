from typing import List, Optional
from core.structures import ListNode, TreeNode
class TimeMap:
    def __init__(self):
        pass
    def set(self, key: str, value: str, timestamp: int) -> None:
        """Record value for key at timestamp (timestamps increase across calls)."""
        pass
    def get(self, key: str, timestamp: int) -> str:
        """Value of the latest set on key at or before timestamp, or ""."""
        pass
