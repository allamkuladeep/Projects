from typing import List, Optional
from core.structures import ListNode, TreeNode
def equations_possible(equations: List[str]) -> bool:
    parent = list(range(26))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for e in equations:
        if e[1] == "=":
            parent[find(ord(e[0]) - 97)] = find(ord(e[3]) - 97)
    for e in equations:
        if e[1] == "!" and find(ord(e[0]) - 97) == find(ord(e[3]) - 97):
            return False
    return True
