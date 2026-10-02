from typing import List, Optional
from core.structures import ListNode, TreeNode
def build_tree(preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
    index = {v: i for i, v in enumerate(inorder)}
    pre = 0

    def build(lo: int, hi: int) -> Optional[TreeNode]:
        nonlocal pre
        if lo > hi:
            return None
        root = TreeNode(preorder[pre])
        pre += 1
        mid = index[root.val]
        root.left = build(lo, mid - 1)
        root.right = build(mid + 1, hi)
        return root

    return build(0, len(inorder) - 1)
