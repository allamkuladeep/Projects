from typing import List, Optional
from core.structures import ListNode, TreeNode
def serialize(root: Optional[TreeNode]) -> str:
    out = []
    stack = [root]
    while stack:
        node = stack.pop()
        if node is None:
            # TODO: write the null marker
            raise NotImplementedError("TODO: append '#' and continue")
        out.append(str(node.val))
        # TODO: push the children so that the LEFT one is popped first
        raise NotImplementedError("TODO: push node.right, then node.left")
    return ",".join(out)
