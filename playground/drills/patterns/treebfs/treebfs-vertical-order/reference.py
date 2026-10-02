from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque


def vertical_traversal(root: Optional[TreeNode]) -> List[List[int]]:
    if root is None:
        return []
    cols = {}
    q = deque([(root, 0, 0)])
    while q:
        node, row, col = q.popleft()
        cols.setdefault(col, []).append((row, node.val))
        if node.left is not None:
            q.append((node.left, row + 1, col - 1))
        if node.right is not None:
            q.append((node.right, row + 1, col + 1))
    return [[v for _, v in sorted(cols[c])] for c in sorted(cols)]
