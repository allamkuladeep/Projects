from typing import List, Optional
from core.structures import ListNode, TreeNode


def morris_inorder(root: Optional[TreeNode]) -> List[int]:
    out, cur = [], root
    while cur is not None:
        if cur.left is None:
            out.append(cur.val)
            cur = cur.right
        else:
            pred = cur.left                 # inorder predecessor = rightmost node of the left subtree
            while pred.right is not None and pred.right is not cur:
                pred = pred.right
            if pred.right is None:
                # TODO: first visit -- thread pred.right back to cur, then move cur to its left child
                raise NotImplementedError("TODO: create the thread and descend left")
            else:
                pred.right = None           # second visit: cut the thread
                out.append(cur.val)
                cur = cur.right
    return out
