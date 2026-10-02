from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque


def vertical_traversal(root: Optional[TreeNode]) -> List[List[int]]:
    if root is None:
        return []
    cols = {}                         # col -> list of (row, val)
    q = deque([(root, 0, 0)])
    while q:
        node, row, col = q.popleft()
        cols.setdefault(col, []).append((row, node.val))
        # TODO: enqueue the children with their (row, col) coordinates
        raise NotImplementedError("TODO: push (left, row + 1, col - 1) and (right, row + 1, col + 1)")
    return [[v for _, v in sorted(cols[c])] for c in sorted(cols)]
