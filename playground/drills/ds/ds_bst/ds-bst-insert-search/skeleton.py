from typing import List, Optional
from core.structures import ListNode, TreeNode


class BST:
    def __init__(self) -> None:
        self.root = None

    def insert(self, key: int) -> bool:
        if self.root is None:
            self.root = TreeNode(key)
            return True
        cur = self.root
        while True:
            if key == cur.val:
                return False
            # TODO: go left or right; when that child is None, attach TreeNode(key) there and return True
            raise NotImplementedError("TODO: descend and attach the new node")

    def search(self, key: int) -> bool:
        cur = self.root
        while cur is not None:
            if key == cur.val:
                return True
            cur = cur.left if key < cur.val else cur.right
        return False

    def min_key(self) -> Optional[int]:
        cur = self.root
        if cur is None:
            return None
        while cur.left is not None:     # leftmost node
            cur = cur.left
        return cur.val

    def max_key(self) -> Optional[int]:
        cur = self.root
        if cur is None:
            return None
        # TODO: walk to the rightmost node
        return cur.val

    def tree(self) -> Optional[TreeNode]:
        return self.root
