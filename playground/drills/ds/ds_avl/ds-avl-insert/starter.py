from typing import List, Optional
from core.structures import ListNode, TreeNode


class AVLTree:
    def __init__(self) -> None:
        """Empty tree."""
        pass

    def insert(self, key: int) -> None:
        """BST insert, then rebalance on the way up; duplicates are ignored."""
        pass

    def contains(self, key: int) -> bool:
        """True when key is in the tree."""
        pass

    def height(self) -> int:
        """Height of the tree: 0 when empty, 1 for a single node."""
        pass

    def tree(self) -> Optional[TreeNode]:
        """The root node (compared in level order), or None when empty."""
        pass
