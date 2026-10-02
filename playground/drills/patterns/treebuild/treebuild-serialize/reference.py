from typing import List, Optional
from core.structures import ListNode, TreeNode
def serialize(root: Optional[TreeNode]) -> str:
    out = []
    stack = [root]
    while stack:
        node = stack.pop()
        if node is None:
            out.append("#")
            continue
        out.append(str(node.val))
        stack.append(node.right)
        stack.append(node.left)
    return ",".join(out)
