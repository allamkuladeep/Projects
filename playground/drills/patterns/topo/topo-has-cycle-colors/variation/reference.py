from typing import List, Optional
from core.structures import ListNode, TreeNode
def eventual_safe_nodes(graph: List[List[int]]) -> List[int]:
    n = len(graph)
    color = [0] * n                 # 0 white, 1 gray (or unsafe), 2 safe

    def safe(u: int) -> bool:
        if color[u]:
            return color[u] == 2
        color[u] = 1
        for v in graph[u]:
            if not safe(v):
                return False        # u stays gray = unsafe
        color[u] = 2
        return True

    return [u for u in range(n) if safe(u)]
