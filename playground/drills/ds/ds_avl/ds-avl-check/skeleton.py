from typing import List, Optional
from core.structures import ListNode, TreeNode


def avl_height(root: Optional[TreeNode]) -> int:
    def walk(node: Optional[TreeNode], lo: Optional[int], hi: Optional[int]) -> int:
        """Height of the subtree, or -1 if it breaks the BST bounds (lo, hi) or the balance rule."""
        if node is None:
            return 0
        if (lo is not None and node.val <= lo) or (hi is not None and node.val >= hi):
            return -1
        hl = walk(node.left, lo, node.val)
        if hl < 0:
            return -1
        hr = walk(node.right, node.val, hi)
        if hr < 0:
            return -1
        # TODO: return -1 when the two subtree heights differ by more than 1
        return 1 + max(hl, hr)

    return walk(root, None, None)
