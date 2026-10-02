from typing import List, Optional
from core.structures import ListNode, TreeNode


def range_query(root: Optional[TreeNode], lo: int, hi: int) -> List[int]:
    out = []

    def walk(node: Optional[TreeNode]) -> None:
        if node is None:
            return
        if node.val > lo:               # keys >= lo may exist on the left
            walk(node.left)
        if lo <= node.val <= hi:
            out.append(node.val)
        if node.val < hi:               # keys <= hi may exist on the right
            walk(node.right)

    walk(root)
    return out
