from typing import List, Optional
from core.structures import ListNode, TreeNode


class CircularDeque:
    def __init__(self, k):
        self.buf = [0] * k
        self.k = k
        self.head = 0                    # index of the front item
        self.count = 0

    def insert_front(self, x):
        if self.count == self.k:
            return False
        # TODO: step head back one slot modulo k, write x there, grow count
        raise NotImplementedError("TODO: insert at the front")

    def insert_last(self, x):
        if self.count == self.k:
            return False
        self.buf[(self.head + self.count) % self.k] = x
        self.count += 1
        return True

    def delete_front(self):
        if self.count == 0:
            return False
        self.head = (self.head + 1) % self.k
        self.count -= 1
        return True

    def delete_last(self):
        if self.count == 0:
            return False
        # TODO: the back slot is implied by head + count -- what single change removes it?
        raise NotImplementedError("TODO: delete at the back")

    def get_front(self):
        return self.buf[self.head] if self.count else -1

    def get_rear(self):
        return self.buf[(self.head + self.count - 1) % self.k] if self.count else -1

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == self.k
