from typing import List, Optional
from core.structures import ListNode, TreeNode
def build_tree(preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
    index = {v: i for i, v in enumerate(inorder)}
    pre = 0

    def build(lo: int, hi: int) -> Optional[TreeNode]:
        """Subtree whose inorder values are inorder[lo..hi]."""
        nonlocal pre
        if lo > hi:
            return None
        # TODO: take preorder[pre] as the root, advance pre, find its inorder position,
        # TODO: then build the left range before the right range
        raise NotImplementedError("TODO: root = TreeNode(preorder[pre]); split at index[root.val]")

    return build(0, len(inorder) - 1)
