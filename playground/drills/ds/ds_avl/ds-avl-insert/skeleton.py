from typing import List, Optional
from core.structures import ListNode, TreeNode


def _h(node: Optional[TreeNode]) -> int:
    return node.height if node is not None else 0


def _fix(node: TreeNode) -> None:
    node.height = 1 + max(_h(node.left), _h(node.right))


def _rotate_right(y: TreeNode) -> TreeNode:
    x = y.left
    y.left = x.right
    x.right = y
    _fix(y)                             # y is now below x: fix it first
    _fix(x)
    return x


def _rotate_left(x: TreeNode) -> TreeNode:
    y = x.right
    x.right = y.left
    y.left = x
    _fix(x)
    _fix(y)
    return y


def _rebalance(node: TreeNode) -> TreeNode:
    _fix(node)
    balance = _h(node.left) - _h(node.right)
    if balance > 1:
        # TODO: left-heavy. If node.left leans right (left-right case), rotate node.left left first;
        #       then rotate node right and return the new subtree root
        raise NotImplementedError("TODO: left-heavy rebalance")
    if balance < -1:
        if _h(node.right.right) < _h(node.right.left):
            node.right = _rotate_right(node.right)      # right-left case
        return _rotate_left(node)
    return node


def _insert(node: Optional[TreeNode], key: int) -> TreeNode:
    if node is None:
        leaf = TreeNode(key)
        leaf.height = 1
        return leaf
    if key < node.val:
        node.left = _insert(node.left, key)
    elif key > node.val:
        node.right = _insert(node.right, key)
    else:
        return node                     # duplicate: nothing changes
    return _rebalance(node)


class AVLTree:
    def __init__(self) -> None:
        self.root = None

    def insert(self, key: int) -> None:
        self.root = _insert(self.root, key)

    def contains(self, key: int) -> bool:
        cur = self.root
        while cur is not None:
            if key == cur.val:
                return True
            cur = cur.left if key < cur.val else cur.right
        return False

    def height(self) -> int:
        return _h(self.root)

    def tree(self) -> Optional[TreeNode]:
        return self.root
