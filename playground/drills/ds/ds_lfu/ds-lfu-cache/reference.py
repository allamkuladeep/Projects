from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import OrderedDict


class LFUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.entry = {}            # key -> [value, freq]
        self.buckets = {}          # freq -> OrderedDict of keys, least recent first
        self.min_freq = 0

    def _touch(self, key: int) -> None:
        e = self.entry[key]
        f = e[1]
        b = self.buckets[f]
        del b[key]
        if not b:
            del self.buckets[f]
            if self.min_freq == f:
                self.min_freq = f + 1
        e[1] = f + 1
        self.buckets.setdefault(f + 1, OrderedDict())[key] = None

    def get(self, key: int) -> int:
        if key not in self.entry:
            return -1
        self._touch(key)
        return self.entry[key][0]

    def put(self, key: int, value: int) -> None:
        if key in self.entry:
            self.entry[key][0] = value
            self._touch(key)
            return
        if len(self.entry) == self.cap:
            b = self.buckets[self.min_freq]
            old, _ = b.popitem(last=False)
            if not b:
                del self.buckets[self.min_freq]
            del self.entry[old]
        self.entry[key] = [value, 1]
        self.buckets.setdefault(1, OrderedDict())[key] = None
        self.min_freq = 1
