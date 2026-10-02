from typing import List, Optional
from core.structures import ListNode, TreeNode


def rotate(root: TreeNode, direction: str) -> TreeNode:
    if direction == "left":
        # TODO: y = root.right; move y.left under root as its right child; make root y's left child; return y
        raise NotImplementedError("TODO: left rotation")
    x = root.left                       # right rotation: mirror image of the left one
    root.left = x.right
    x.right = root
    return x
