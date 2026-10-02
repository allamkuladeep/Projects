from typing import List, Optional
from core.structures import ListNode, TreeNode


class _Node:
    __slots__ = ("children", "end")

    def __init__(self) -> None:
        self.children = {}
        self.end = False


class WordDictionary:
    def __init__(self) -> None:
        self.root = _Node()

    def add_word(self, word: str) -> None:
        node = self.root
        for ch in word:
            nxt = node.children.get(ch)
            if nxt is None:
                nxt = node.children[ch] = _Node()
            node = nxt
        node.end = True

    def search(self, pattern: str) -> bool:
        def dfs(node: _Node, i: int) -> bool:
            if i == len(pattern):
                return node.end
            ch = pattern[i]
            if ch == ".":
                # TODO: try every child; return True if any of them matches the rest (dfs(child, i + 1))
                return False
            child = node.children.get(ch)
            return child is not None and dfs(child, i + 1)

        return dfs(self.root, 0)
