from typing import List, Optional
from core.structures import ListNode, TreeNode


class UnionFind:
    def __init__(self, n: int):
        """n singleton sets, every rank 0."""
        pass

    def find(self, x: int) -> int:
        """Root of x's set, compressing the path."""
        pass

    def union(self, a: int, b: int) -> bool:
        """Union by rank (tie: root of a wins and its rank grows). False if already joined."""
        pass

    def connected(self, a: int, b: int) -> bool:
        """True if a and b share a root."""
        pass

    def rank(self, x: int) -> int:
        """Stored rank of node x."""
        pass
