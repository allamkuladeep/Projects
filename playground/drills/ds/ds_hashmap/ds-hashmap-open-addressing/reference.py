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
        i = key % self.cap
        for _ in range(self.cap):
            s = self.state[i]
            if s == EMPTY:
                return -1
            if s == LIVE and self.keys[i] == key:
                return i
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
        while self.state[i] == LIVE:
            i = (i + 1) % self.cap
        self.state[i], self.keys[i], self.vals[i] = LIVE, key, value
        self.count += 1
        return True

    def get(self, key: int) -> int:
        idx = self._find(key)
        return self.vals[idx] if idx >= 0 else -1

    def remove(self, key: int) -> bool:
        idx = self._find(key)
        if idx < 0:
            return False
        self.state[idx] = DELETED
        self.count -= 1
        return True

    def slot_of(self, key: int) -> int:
        return self._find(key)

    def size(self) -> int:
        return self.count
