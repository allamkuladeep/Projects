from typing import List, Optional
from core.structures import ListNode, TreeNode


def dfs_orders(root: Optional[TreeNode]) -> List[List[int]]:
    pre, ino, post = [], [], []

    def walk(node: Optional[TreeNode]) -> None:
        if node is None:
            return
        pre.append(node.val)
        walk(node.left)
        ino.append(node.val)
        walk(node.right)
        post.append(node.val)

    walk(root)
    return [pre, ino, post]
