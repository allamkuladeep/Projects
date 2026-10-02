from typing import List, Optional
from core.structures import ListNode, TreeNode


class MatrixGraph:
    def __init__(self, n: int):
        """n vertices, an n x n 0/1 adjacency matrix."""
        pass

    def add_edge(self, u: int, v: int) -> bool:
        """Add u -> v; False if it already exists."""
        pass

    def remove_edge(self, u: int, v: int) -> bool:
        """Remove u -> v; False if it did not exist."""
        pass

    def has_edge(self, u: int, v: int) -> bool:
        """True if u -> v exists."""
        pass

    def out_degree(self, u: int) -> int:
        """Edges leaving u."""
        pass

    def in_degree(self, v: int) -> int:
        """Edges entering v."""
        pass

    def neighbors(self, u: int) -> List[int]:
        """Targets of u's outgoing edges, ascending."""
        pass
