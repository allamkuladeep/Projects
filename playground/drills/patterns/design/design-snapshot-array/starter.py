from typing import List, Optional
from core.structures import ListNode, TreeNode
class SnapshotArray:
    def __init__(self, length: int):
        pass
    def set(self, index: int, val: int) -> None:
        """Write val at index."""
        pass
    def snap(self) -> int:
        """Take a snapshot; return its id (0, 1, 2, ...)."""
        pass
    def get(self, index: int, snap_id: int) -> int:
        """Value at index as of snapshot snap_id."""
        pass
