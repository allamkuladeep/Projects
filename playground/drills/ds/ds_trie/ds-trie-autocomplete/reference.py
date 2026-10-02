from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


class _Node:
    __slots__ = ("children", "count")

    def __init__(self) -> None:
        self.children = {}
        self.count = 0


class Autocomplete:
    def __init__(self) -> None:
        self.root = _Node()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            nxt = node.children.get(ch)
            if nxt is None:
                nxt = node.children[ch] = _Node()
            node = nxt
        node.count += 1

    def suggest(self, prefix: str, k: int) -> List[str]:
        node = self.root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return []
        found = []
        stack = [(node, prefix)]
        while stack:
            cur, word = stack.pop()
            if cur.count > 0:
                found.append((-cur.count, word))
            for ch, child in cur.children.items():
                stack.append((child, word + ch))
        return [w for _, w in heapq.nsmallest(k, found)]
