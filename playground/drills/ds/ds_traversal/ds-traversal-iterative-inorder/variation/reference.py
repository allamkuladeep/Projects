from typing import List, Optional
from core.structures import ListNode, TreeNode


def preorder_iterative(root: Optional[TreeNode]) -> List[int]:
    if root is None:
        return []
    out, stack = [], [root]
    while stack:
        node = stack.pop()
        out.append(node.val)
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return out
