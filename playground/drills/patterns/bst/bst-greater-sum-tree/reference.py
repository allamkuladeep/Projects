from typing import List, Optional
from core.structures import ListNode, TreeNode
def convert_bst(root: Optional[TreeNode]) -> None:
    total = 0
    stack, cur = [], root
    while stack or cur is not None:
        while cur is not None:
            stack.append(cur)
            cur = cur.right
        cur = stack.pop()
        total += cur.val
        cur.val = total
        cur = cur.left
