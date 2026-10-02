from typing import List, Optional
from core.structures import ListNode, TreeNode


class RingBuffer:
    def __init__(self, k):
        self.buf = [None] * k
        self.k = k
        self.head = 0
        self.count = 0

    def write(self, x):
        if self.count == self.k:
            old = self.buf[self.head]
            self.buf[self.head] = x
            self.head = (self.head + 1) % self.k
            return old
        self.buf[(self.head + self.count) % self.k] = x
        self.count += 1
        return None

    def read(self):
        if self.count == 0:
            return None
        x = self.buf[self.head]
        self.head = (self.head + 1) % self.k
        self.count -= 1
        return x

    def size(self):
        return self.count

    def snapshot(self):
        return [self.buf[(self.head + i) % self.k] for i in range(self.count)]
