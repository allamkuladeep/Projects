from typing import List, Optional
from core.structures import ListNode, TreeNode
class TimeMapAnyOrder:
    def __init__(self):
        pass
    def set(self, key: str, value: str, timestamp: int) -> None:
        """Record value for key at timestamp (any order; same timestamp overwrites)."""
        pass
    def get(self, key: str, timestamp: int) -> str:
        """Value with the largest timestamp <= timestamp for key, or ""."""
        pass
