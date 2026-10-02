from typing import List, Optional
from core.structures import ListNode, TreeNode


def delete_node(root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
    parent, cur = None, root
    while cur is not None and cur.val != key:
        parent, cur = cur, (cur.left if key < cur.val else cur.right)
    if cur is None:
        return root                     # key not present
    if cur.left is not None and cur.right is not None:
        # TODO: find the in-order successor s (leftmost node of cur.right) and its parent sp,
        #       copy s.val into cur, then set parent, cur = sp, s so the code below unlinks s
        raise NotImplementedError("TODO: two-children case via the in-order successor")
    child = cur.left if cur.left is not None else cur.right    # at most one child now
    if parent is None:
        return child                    # deleting the root
    if parent.left is cur:
        parent.left = child
    else:
        parent.right = child
    return root
