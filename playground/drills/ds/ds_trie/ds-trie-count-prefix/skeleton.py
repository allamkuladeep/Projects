from typing import List, Optional
from core.structures import ListNode, TreeNode


class _Node:
    __slots__ = ("children", "pass_count", "end_count")

    def __init__(self) -> None:
        self.children = {}
        self.pass_count = 0             # stored words whose path goes through this node
        self.end_count = 0              # stored words that end exactly here


class WordCounter:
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
            # TODO: this word now passes through node -- update its pass_count
        node.end_count += 1

    def count_equal(self, word: str) -> int:
        node = self._walk(word)
        return node.end_count if node is not None else 0

    def count_prefix(self, prefix: str) -> int:
        node = self._walk(prefix)
        return node.pass_count if node is not None else 0

    def erase(self, word: str) -> None:
        if self.count_equal(word) == 0:
            return
        node = self.root
        for ch in word:
            nxt = node.children[ch]
            nxt.pass_count -= 1
            if nxt.pass_count == 0:
                del node.children[ch]   # nothing else lives below: drop the whole branch
                return
            node = nxt
        node.end_count -= 1
