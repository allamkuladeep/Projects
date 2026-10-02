from typing import List, Optional
from core.structures import ListNode, TreeNode
def flatten(root: Optional[TreeNode]) -> None:
    cur = root
    while cur is not None:
        if cur.left is not None:
            pred = cur.left
            while pred.right is not None:
                pred = pred.right
            pred.right = cur.right
            cur.right = cur.left
            cur.left = None
        cur = cur.right
