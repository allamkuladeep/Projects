from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import OrderedDict


class EvictingLRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.items = OrderedDict()     # last = most recent

    def get(self, key: int) -> int:
        if key not in self.items:
            return -1
        self.items.move_to_end(key)
        return self.items[key]

    def _shrink(self) -> List[int]:
        out = []
        while len(self.items) > self.cap:
            out.append(self.items.popitem(last=False)[0])
        return out

    def put(self, key: int, value: int) -> List[int]:
        self.items[key] = value
        self.items.move_to_end(key)
        return self._shrink()

    def resize(self, new_capacity: int) -> List[int]:
        self.cap = new_capacity
        return self._shrink()
