from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


class _Node:
    __slots__ = ("children", "count")

    def __init__(self) -> None:
        self.children = {}
        self.count = 0                  # how many times the word ending here was inserted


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
        for ch in prefix:               # walk to the prefix node
            node = node.children.get(ch)
            if node is None:
                return []
        found = []                      # (-count, word) for every word under the prefix
        stack = [(node, prefix)]
        while stack:
            cur, word = stack.pop()
            # TODO: if cur.count > 0, record (-cur.count, word) in found
            for ch, child in cur.children.items():
                stack.append((child, word + ch))
        return [w for _, w in heapq.nsmallest(k, found)]
