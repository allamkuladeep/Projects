from typing import List, Optional
from core.structures import ListNode, TreeNode
class _Bucket:
    def __init__(self, count: int):
        self.count = count
        self.keys = set()
        self.prev = None
        self.next = None
class AllOne:
    def __init__(self):
        self.head = _Bucket(0)
        self.tail = _Bucket(0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.where = {}
    def _add_after(self, b: _Bucket, count: int) -> _Bucket:
        nb = _Bucket(count)
        nb.prev, nb.next = b, b.next
        b.next.prev = nb
        b.next = nb
        return nb
    def _unlink(self, b: _Bucket) -> None:
        b.prev.next = b.next
        b.next.prev = b.prev
    def inc(self, key: str) -> None:
        b = self.where.get(key, self.head)
        nxt = b.next
        if nxt is self.tail or nxt.count != b.count + 1:
            nxt = self._add_after(b, b.count + 1)
        nxt.keys.add(key)
        self.where[key] = nxt
        if b is not self.head:
            b.keys.discard(key)
            if not b.keys:
                self._unlink(b)
    def dec(self, key: str) -> None:
        b = self.where[key]
        if b.count == 1:
            del self.where[key]
        else:
            prv = b.prev
            if prv is self.head or prv.count != b.count - 1:
                prv = self._add_after(b.prev, b.count - 1)
            prv.keys.add(key)
            self.where[key] = prv
        b.keys.discard(key)
        if not b.keys:
            self._unlink(b)
    def get_max_key(self) -> str:
        b = self.tail.prev
        return next(iter(b.keys)) if b is not self.head else ""
    def get_min_key(self) -> str:
        b = self.head.next
        return next(iter(b.keys)) if b is not self.tail else ""
