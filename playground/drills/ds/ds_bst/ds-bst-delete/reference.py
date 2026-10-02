from typing import List, Optional
from core.structures import ListNode, TreeNode


def delete_node(root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
    parent, cur = None, root
    while cur is not None and cur.val != key:
        parent, cur = cur, (cur.left if key < cur.val else cur.right)
    if cur is None:
        return root
    if cur.left is not None and cur.right is not None:
        sp, s = cur, cur.right
        while s.left is not None:
            sp, s = s, s.left
        cur.val = s.val
        parent, cur = sp, s
    child = cur.left if cur.left is not None else cur.right
    if parent is None:
        return child
    if parent.left is cur:
        parent.left = child
    else:
        parent.right = child
    return root
