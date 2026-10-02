from typing import List, Optional
from core.structures import ListNode, TreeNode


def rob_tree(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0
    order, stack = [], [root]
    while stack:                       # pre-order; reversed it is a valid post-order
        node = stack.pop()
        order.append(node)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    best = {None: (0, 0)}
    for node in reversed(order):
        lt, ls = best[node.left]
        rt, rs = best[node.right]
        best[node] = (node.val + ls + rs, max(lt, ls) + max(rt, rs))
    return max(best[root])
