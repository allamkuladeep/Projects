from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import OrderedDict


class LFUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.entry = {}            # key -> [value, freq]
        self.buckets = {}          # freq -> OrderedDict of keys, least recent first
        self.minf = 0

    def _touch(self, key: int) -> None:
        e = self.entry[key]
        f = e[1]
        # TODO: take key out of bucket f (drop the bucket if empty, and bump minf if f was the minimum),
        #       then append it to bucket f + 1 and store the new frequency
        raise NotImplementedError("TODO: move key to the next frequency bucket")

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
            b = self.buckets[self.minf]
            old, _ = b.popitem(last=False)
            if not b:
                del self.buckets[self.minf]
            del self.entry[old]
        # TODO: insert key with frequency 1 into bucket 1 and reset minf
        raise NotImplementedError("TODO: insert a new key")

    def freq(self, key: int) -> int:
        e = self.entry.get(key)
        return e[1] if e else 0

    def min_freq(self) -> int:
        return self.minf if self.entry else 0
