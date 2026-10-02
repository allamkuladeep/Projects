from typing import List, Optional
from core.structures import ListNode, TreeNode
def recover_tree(root: TreeNode) -> None:
    first = second = prev = None
    stack, cur = [], root
    while stack or cur is not None:
        while cur is not None:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        if prev is not None and prev.val > cur.val:
            # TODO: remember prev at the FIRST drop, and cur at every drop (the last one wins)
            raise NotImplementedError("TODO: if first is None: first = prev; second = cur")
        prev = cur
        cur = cur.right
    first.val, second.val = second.val, first.val
