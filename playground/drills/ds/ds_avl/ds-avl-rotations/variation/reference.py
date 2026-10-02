from typing import List, Optional
from core.structures import ListNode, TreeNode


def _rotate_left(x: TreeNode) -> TreeNode:
    y = x.right
    x.right = y.left
    y.left = x
    return y


def _rotate_right(y: TreeNode) -> TreeNode:
    x = y.left
    y.left = x.right
    x.right = y
    return x


def rotate_double(root: TreeNode, direction: str) -> TreeNode:
    if direction == "left_right":
        root.left = _rotate_left(root.left)
        return _rotate_right(root)
    root.right = _rotate_right(root.right)
    return _rotate_left(root)
