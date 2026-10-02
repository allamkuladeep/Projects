from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque


def average_of_levels(root: Optional[TreeNode]) -> List[float]:
    if root is None:
        return []
    out = []
    q = deque([root])
    while q:
        size = len(q)
        total = 0
        for _ in range(size):
            node = q.popleft()
            total += node.val
            if node.left is not None:
                q.append(node.left)
            if node.right is not None:
                q.append(node.right)
        out.append(total / size)
    return out
