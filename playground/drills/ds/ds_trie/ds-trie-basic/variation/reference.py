from typing import List, Optional
from core.structures import ListNode, TreeNode


class _Node:
    __slots__ = ("children", "end")

    def __init__(self) -> None:
        self.children = {}
        self.end = False


class Trie:
    def __init__(self) -> None:
        self.root = _Node()

    def _walk(self, s: str) -> Optional[_Node]:
        node = self.root
        for ch in s:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            nxt = node.children.get(ch)
            if nxt is None:
                nxt = node.children[ch] = _Node()
            node = nxt
        node.end = True

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.end

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None

    def delete(self, word: str) -> bool:
        path = [self.root]
        node = self.root
        for ch in word:
            node = node.children.get(ch)
            if node is None:
                return False
            path.append(node)
        if not node.end:
            return False
        node.end = False
        for i in range(len(word) - 1, -1, -1):      # prune from the bottom up
            child = path[i + 1]
            if child.end or child.children:
                break
            del path[i].children[word[i]]
        return True
