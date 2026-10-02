from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque


def zigzag_level_order(root: Optional[TreeNode]) -> List[List[int]]:
    if root is None:
        return []
    out = []
    q = deque([root])
    left_to_right = True
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left is not None:
                q.append(node.left)
            if node.right is not None:
                q.append(node.right)
        out.append(level if left_to_right else level[::-1])
        left_to_right = not left_to_right
    return out
