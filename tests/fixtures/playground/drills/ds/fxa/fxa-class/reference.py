from typing import List, Optional
from core.structures import ListNode, TreeNode


class KeyCounter:
    def __init__(self):
        self.counts = {}

    def add(self, key: str) -> None:
        self.counts[key] = self.counts.get(key, 0) + 1

    def get(self, key: str) -> int:
        return self.counts.get(key, 0)

    def discard(self, key: str) -> bool:
        if self.counts.get(key, 0) > 0:
            self.counts[key] -= 1
            return True
        return False
