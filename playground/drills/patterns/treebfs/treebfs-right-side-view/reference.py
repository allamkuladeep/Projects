from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque


def right_side_view(root: Optional[TreeNode]) -> List[int]:
    if root is None:
        return []
    view = []
    q = deque([root])
    while q:
        size = len(q)
        for i in range(size):
            node = q.popleft()
            if i == size - 1:
                view.append(node.val)
            if node.left is not None:
                q.append(node.left)
            if node.right is not None:
                q.append(node.right)
    return view
