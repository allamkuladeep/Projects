from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque


def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    if root is None:
        return []
    out, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):         # exactly the nodes of the current level
            node = q.popleft()
            level.append(node.val)
            # TODO: enqueue node.left and node.right when they are not None
        out.append(level)
    return out
