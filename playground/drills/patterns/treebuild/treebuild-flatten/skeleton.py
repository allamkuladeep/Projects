from typing import List, Optional
from core.structures import ListNode, TreeNode
def flatten(root: Optional[TreeNode]) -> None:
    cur = root
    while cur is not None:
        if cur.left is not None:
            pred = cur.left
            while pred.right is not None:     # rightmost node of the left subtree
                pred = pred.right
            # TODO: hang cur.right under pred, move the left subtree to the right, clear cur.left
            raise NotImplementedError("TODO: pred.right = cur.right; cur.right = cur.left; cur.left = None")
        cur = cur.right
