from typing import List, Optional
from core.structures import ListNode, TreeNode
def mst_edges(n: int, edges: List[List[int]]) -> List[int]:
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    chosen = []
    for i in sorted(range(len(edges)), key=lambda i: edges[i][2]):
        u, v, _ = edges[i]
        # TODO: if u and v are in different components, union them and keep edge i
        raise NotImplementedError("TODO: Kruskal step with find()")
    return chosen
