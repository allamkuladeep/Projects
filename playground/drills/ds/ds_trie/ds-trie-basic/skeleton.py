from typing import List, Optional
from core.structures import ListNode, TreeNode


class _Node:
    __slots__ = ("children", "end")

    def __init__(self) -> None:
        self.children = {}              # char -> _Node
        self.end = False                # a word ends here


class Trie:
    def __init__(self) -> None:
        self.root = _Node()

    def _walk(self, s: str) -> Optional[_Node]:
        """Node reached by following s from the root, or None if the path breaks."""
        node = self.root
        for ch in s:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            # TODO: move node to its child for ch, creating a new _Node first if it is missing
            raise NotImplementedError("TODO: walk and create children")
        node.end = True

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.end

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None
