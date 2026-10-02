from typing import List, Optional
from core.structures import ListNode, TreeNode
def is_balanced(root: Optional[TreeNode]) -> bool:
    def height(node: Optional[TreeNode]) -> int:
        """Height of the subtree, or -1 if it is unbalanced somewhere."""
        if node is None:
            return 0
        lh = height(node.left)
        if lh == -1:
            return -1
        rh = height(node.right)
        if rh == -1:
            return -1
        # TODO: return -1 if the heights differ by more than 1, otherwise this node's height
        raise NotImplementedError("TODO: compare lh and rh, then return -1 or 1 + max(lh, rh)")

    return height(root) != -1
