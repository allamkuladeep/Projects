from typing import List, Optional
from core.structures import ListNode, TreeNode


def dfs_orders(root: Optional[TreeNode]) -> List[List[int]]:
    pre, ino, post = [], [], []

    def walk(node: Optional[TreeNode]) -> None:
        if node is None:
            return
        # TODO: append node.val to pre here (before the children)
        walk(node.left)
        # TODO: append node.val to ino here (between the children)
        walk(node.right)
        # TODO: append node.val to post here (after the children)

    walk(root)
    return [pre, ino, post]
