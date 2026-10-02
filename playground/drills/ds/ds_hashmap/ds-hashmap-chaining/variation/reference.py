from typing import List, Optional
from core.structures import ListNode, TreeNode


class ChainingHashSet:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.buckets = [[] for _ in range(capacity)]
        self.count = 0

    def add(self, key: int) -> None:
        b = self.buckets[key % self.cap]
        if key not in b:
            b.append(key)
            self.count += 1

    def remove(self, key: int) -> bool:
        b = self.buckets[key % self.cap]
        for i, k in enumerate(b):
            if k == key:
                b[i] = b[-1]
                b.pop()
                self.count -= 1
                return True
        return False

    def contains(self, key: int) -> bool:
        return key in self.buckets[key % self.cap]

    def size(self) -> int:
        return self.count
