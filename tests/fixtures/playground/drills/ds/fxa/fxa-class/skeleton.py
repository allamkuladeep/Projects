from typing import List, Optional
from core.structures import ListNode, TreeNode


class KeyCounter:
    def __init__(self):
        self.counts = {}

    def add(self, key: str) -> None:
        # TODO: increment counts[key]
        raise NotImplementedError("TODO: increment the count")

    def get(self, key: str) -> int:
        return self.counts.get(key, 0)

    def discard(self, key: str) -> bool:
        # TODO: decrement when positive and report whether it was
        raise NotImplementedError("TODO: decrement the count")
