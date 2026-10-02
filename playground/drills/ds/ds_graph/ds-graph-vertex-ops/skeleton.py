from typing import List, Optional
from core.structures import ListNode, TreeNode


class Graph:
    def __init__(self):
        self.adj = {}          # vertex -> set of neighbours
        self.edges = 0

    def add_vertex(self, v: int) -> bool:
        if v in self.adj:
            return False
        self.adj[v] = set()
        return True

    def remove_vertex(self, v: int) -> bool:
        if v not in self.adj:
            return False
        # TODO: remove v from every neighbour's set, subtract its degree from the edge count,
        #       then delete v itself
        raise NotImplementedError("TODO: detach and delete the vertex")

    def add_edge(self, u: int, v: int) -> bool:
        if u == v or u not in self.adj or v not in self.adj or v in self.adj[u]:
            return False
        # TODO: link both directions and count the edge
        raise NotImplementedError("TODO: add the undirected edge")

    def remove_edge(self, u: int, v: int) -> bool:
        if u not in self.adj or v not in self.adj[u]:
            return False
        self.adj[u].discard(v)
        self.adj[v].discard(u)
        self.edges -= 1
        return True

    def neighbors(self, v: int) -> Optional[List[int]]:
        return sorted(self.adj[v]) if v in self.adj else None

    def degree(self, v: int) -> int:
        return len(self.adj[v]) if v in self.adj else -1

    def vertex_count(self) -> int:
        return len(self.adj)

    def edge_count(self) -> int:
        return self.edges
