from typing import List, Optional
from core.structures import ListNode, TreeNode


class ComponentTracker:
    def __init__(self, n: int):
        """n singleton components."""
        pass

    def union(self, a: int, b: int) -> bool:
        """Join the components of a and b (union by size); False if already joined."""
        pass

    def count(self) -> int:
        """Number of components."""
        pass

    def size_of(self, x: int) -> int:
        """Size of x's component."""
        pass

    def largest(self) -> int:
        """Size of the largest component."""
        pass
