from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import OrderedDict


class WeightedLRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.items = OrderedDict()     # key -> [value, weight]; last = most recent, first = LRU
        self.total = 0

    def get(self, key: int) -> int:
        if key not in self.items:
            return -1
        self.items.move_to_end(key)
        return self.items[key][0]

    def put(self, key: int, value: int, weight: int) -> None:
        if key in self.items:
            self.total -= self.items[key][1]
        self.items[key] = [value, weight]
        self.items.move_to_end(key)
        self.total += weight
        while self.total > self.cap:
            _, (_, w) = self.items.popitem(last=False)
            self.total -= w

    def total_weight(self) -> int:
        return self.total

    def size(self) -> int:
        return len(self.items)
