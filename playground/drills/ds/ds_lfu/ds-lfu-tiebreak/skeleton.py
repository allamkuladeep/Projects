from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import OrderedDict


class TieBreakLFU:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.entry = {}            # key -> [value, freq]
        self.buckets = {}          # freq -> OrderedDict of keys, least recent first
        self.minf = 0

    def _touch(self, key: int) -> None:
        e = self.entry[key]
        f = e[1]
        b = self.buckets[f]
        del b[key]
        if not b:
            del self.buckets[f]
            if self.minf == f:
                self.minf = f + 1
        e[1] = f + 1
        # TODO: append key at the most-recent end of bucket f + 1
        raise NotImplementedError("TODO: join the next bucket at its back")

    def get(self, key: int) -> int:
        if key not in self.entry:
            return -1
        self._touch(key)
        return self.entry[key][0]

    def put(self, key: int, value: int) -> int:
        if key in self.entry:
            self.entry[key][0] = value
            self._touch(key)
            return -1
        evicted = -1
        if len(self.entry) == self.cap:
            # TODO: pop the FRONT (least recent) key of bucket minf, drop the bucket if empty,
            #       delete its entry and remember it in `evicted`
            raise NotImplementedError("TODO: evict with the LRU tie-break")
        self.entry[key] = [value, 1]
        self.buckets.setdefault(1, OrderedDict())[key] = None
        self.minf = 1
        return evicted

    def bucket(self, f: int) -> List[int]:
        return list(self.buckets.get(f, ()))
