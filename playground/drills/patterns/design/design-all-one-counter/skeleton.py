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
        self.head = _Bucket(0)          # sentinels: head.next is the min bucket, tail.prev the max
        self.tail = _Bucket(0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.where = {}                 # key -> bucket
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
        # TODO: move key to the bucket with count - 1 (create it after b.prev if missing),
        #       or forget the key when its count was 1; unlink b if it becomes empty
        raise NotImplementedError("TODO: decrement by moving to the previous bucket")
    def get_max_key(self) -> str:
        b = self.tail.prev
        return next(iter(b.keys)) if b is not self.head else ""
    def get_min_key(self) -> str:
        b = self.head.next
        return next(iter(b.keys)) if b is not self.tail else ""
