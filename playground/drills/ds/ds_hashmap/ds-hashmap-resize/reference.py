from typing import List, Optional
from core.structures import ListNode, TreeNode


class ResizingHashMap:
    def __init__(self):
        self.cap = 8
        self.buckets = [[] for _ in range(self.cap)]
        self.count = 0

    def _rehash(self, new_cap: int) -> None:
        old = self.buckets
        self.cap = new_cap
        self.buckets = [[] for _ in range(new_cap)]
        for b in old:
            for pair in b:
                self.buckets[pair[0] % new_cap].append(pair)

    def put(self, key: int, value: int) -> None:
        b = self.buckets[key % self.cap]
        for pair in b:
            if pair[0] == key:
                pair[1] = value
                return
        b.append([key, value])
        self.count += 1
        if 4 * self.count > 3 * self.cap:
            self._rehash(2 * self.cap)

    def get(self, key: int) -> int:
        for k, v in self.buckets[key % self.cap]:
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> bool:
        b = self.buckets[key % self.cap]
        for i, pair in enumerate(b):
            if pair[0] == key:
                b[i] = b[-1]
                b.pop()
                self.count -= 1
                return True
        return False

    def size(self) -> int:
        return self.count

    def capacity(self) -> int:
        return self.cap

    def chain_length(self, key: int) -> int:
        return len(self.buckets[key % self.cap])
