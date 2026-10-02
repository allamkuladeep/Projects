from typing import List, Optional
from core.structures import ListNode, TreeNode


def rotate(root: TreeNode, direction: str) -> TreeNode:
    if direction == "left":
        y = root.right
        root.right = y.left
        y.left = root
        return y
    x = root.left
    root.left = x.right
    x.right = root
    return x
