from typing import List, Optional
from core.structures import ListNode, TreeNode


class ChainingHashMap:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.buckets = [[] for _ in range(capacity)]
        self.count = 0

    def _bucket(self, key: int) -> list:
        return self.buckets[key % self.cap]

    def put(self, key: int, value: int) -> None:
        b = self._bucket(key)
        for pair in b:
            if pair[0] == key:
                pair[1] = value
                return
        b.append([key, value])
        self.count += 1

    def get(self, key: int) -> int:
        for k, v in self._bucket(key):
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> bool:
        b = self._bucket(key)
        for i, pair in enumerate(b):
            if pair[0] == key:
                b[i] = b[-1]        # swap-with-last then pop: O(1) unlink
                b.pop()
                self.count -= 1
                return True
        return False

    def size(self) -> int:
        return self.count

    def bucket_lengths(self) -> List[int]:
        return [len(b) for b in self.buckets]
