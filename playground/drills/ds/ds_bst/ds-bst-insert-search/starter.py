from typing import List, Optional
from core.structures import ListNode, TreeNode


class BST:
    def __init__(self) -> None:
        """Empty tree."""
        pass

    def insert(self, key: int) -> bool:
        """Insert key; return False without changing anything if it is already present."""
        pass

    def search(self, key: int) -> bool:
        """True when key is in the tree."""
        pass

    def min_key(self) -> Optional[int]:
        """Smallest key, or None when empty."""
        pass

    def max_key(self) -> Optional[int]:
        """Largest key, or None when empty."""
        pass

    def tree(self) -> Optional[TreeNode]:
        """The root node (compared in level order)."""
        pass
