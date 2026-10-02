from typing import List, Optional
from core.structures import ListNode, TreeNode


class ChainingHashMap:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.buckets = [[] for _ in range(capacity)]   # each bucket: list of [key, value]
        self.count = 0

    def _bucket(self, key: int) -> list:
        return self.buckets[key % self.cap]

    def put(self, key: int, value: int) -> None:
        b = self._bucket(key)
        for pair in b:
            if pair[0] == key:
                # TODO: overwrite the value in place and return
                raise NotImplementedError("TODO: overwrite an existing key")
        # TODO: append the new pair and bump the count
        raise NotImplementedError("TODO: insert a new key into its chain")

    def get(self, key: int) -> int:
        for k, v in self._bucket(key):
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> bool:
        b = self._bucket(key)
        for i, pair in enumerate(b):
            if pair[0] == key:
                # TODO: delete b[i], decrement the count, report success
                raise NotImplementedError("TODO: unlink the pair from its chain")
        return False

    def size(self) -> int:
        return self.count

    def bucket_lengths(self) -> List[int]:
        return [len(b) for b in self.buckets]
