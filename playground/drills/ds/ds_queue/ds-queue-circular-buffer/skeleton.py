from typing import List, Optional
from core.structures import ListNode, TreeNode


class CircularQueue:
    def __init__(self, k):
        self.buf = [0] * k
        self.k = k
        self.head = 0                    # index of the front item
        self.count = 0                   # number of stored items

    def en_queue(self, x):
        if self.count == self.k:
            return False
        # TODO: write x at the next free slot, (head + count) % k, and grow count
        raise NotImplementedError("TODO: enqueue into the ring")

    def de_queue(self):
        if self.count == 0:
            return False
        # TODO: advance head modulo k and shrink count
        raise NotImplementedError("TODO: dequeue from the ring")

    def front(self):
        return self.buf[self.head] if self.count else -1

    def rear(self):
        # TODO: the back item lives at (head + count - 1) % k
        return -1

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == self.k
