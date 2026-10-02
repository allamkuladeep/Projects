from typing import List, Optional
from core.structures import ListNode, TreeNode


class ArrayStack:
    def __init__(self, capacity):
        self.data = [None] * capacity    # fixed backing storage
        self.top = 0                     # number of items == index of the next free slot

    def push(self, x):
        if self.top == len(self.data):
            return False
        # TODO: write x into the next free slot and advance top
        raise NotImplementedError("TODO: push onto the array")

    def pop(self):
        if self.top == 0:
            return None
        # TODO: step top back and return (and clear) the item there
        raise NotImplementedError("TODO: pop from the array")

    def peek(self):
        return self.data[self.top - 1] if self.top else None

    def is_empty(self):
        return self.top == 0

    def is_full(self):
        return self.top == len(self.data)

    def size(self):
        return self.top
