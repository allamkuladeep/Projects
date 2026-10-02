from typing import List, Optional
from core.structures import ListNode, TreeNode


class Graph:
    def __init__(self):
        """Empty undirected graph (adjacency list: vertex -> neighbour set)."""
        pass

    def add_vertex(self, v: int) -> bool:
        """False if v already exists."""
        pass

    def remove_vertex(self, v: int) -> bool:
        """Remove v and all its edges; False if v is missing."""
        pass

    def add_edge(self, u: int, v: int) -> bool:
        """False if an endpoint is missing, u == v, or the edge exists."""
        pass

    def remove_edge(self, u: int, v: int) -> bool:
        """False if the edge does not exist."""
        pass

    def neighbors(self, v: int) -> Optional[List[int]]:
        """Sorted neighbours, or None if v is missing."""
        pass

    def degree(self, v: int) -> int:
        """Neighbour count, or -1 if v is missing."""
        pass

    def vertex_count(self) -> int:
        """Number of vertices."""
        pass

    def edge_count(self) -> int:
        """Number of undirected edges."""
        pass
