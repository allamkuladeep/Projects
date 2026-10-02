from typing import List, Optional
from core.structures import ListNode, TreeNode


class CircularQueue:
    def __init__(self, k):
        self.buf = [0] * k
        self.k = k
        self.head = 0
        self.count = 0

    def en_queue(self, x):
        if self.count == self.k:
            return False
        self.buf[(self.head + self.count) % self.k] = x
        self.count += 1
        return True

    def de_queue(self):
        if self.count == 0:
            return False
        self.head = (self.head + 1) % self.k
        self.count -= 1
        return True

    def front(self):
        return self.buf[self.head] if self.count else -1

    def rear(self):
        return self.buf[(self.head + self.count - 1) % self.k] if self.count else -1

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == self.k
