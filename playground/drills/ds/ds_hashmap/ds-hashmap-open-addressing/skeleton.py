from typing import List, Optional
from core.structures import ListNode, TreeNode

EMPTY, LIVE, DELETED = 0, 1, 2


class LinearProbingMap:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.state = [EMPTY] * capacity
        self.keys = [0] * capacity
        self.vals = [0] * capacity
        self.count = 0

    def _find(self, key: int) -> int:
        """Slot index of key, or -1."""
        i = key % self.cap
        for _ in range(self.cap):
            # TODO: stop at EMPTY (-1); return i on a LIVE slot holding key; walk past DELETED
            raise NotImplementedError("TODO: probe one slot")
            i = (i + 1) % self.cap
        return -1

    def put(self, key: int, value: int) -> bool:
        idx = self._find(key)
        if idx >= 0:
            self.vals[idx] = value
            return True
        if self.count == self.cap:
            return False
        i = key % self.cap
        # TODO: advance i to the first slot that is not LIVE, then store key/value there as LIVE
        raise NotImplementedError("TODO: insert into the first non-live slot")

    def get(self, key: int) -> int:
        idx = self._find(key)
        return self.vals[idx] if idx >= 0 else -1

    def remove(self, key: int) -> bool:
        idx = self._find(key)
        if idx < 0:
            return False
        # TODO: mark the slot as a tombstone (not EMPTY) and decrement the count
        raise NotImplementedError("TODO: leave a tombstone")

    def slot_of(self, key: int) -> int:
        return self._find(key)

    def size(self) -> int:
        return self.count
