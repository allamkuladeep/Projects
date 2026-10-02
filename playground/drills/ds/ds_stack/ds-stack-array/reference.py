from typing import List, Optional
from core.structures import ListNode, TreeNode


class ArrayStack:
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.top = 0

    def push(self, x):
        if self.top == len(self.data):
            return False
        self.data[self.top] = x
        self.top += 1
        return True

    def pop(self):
        if self.top == 0:
            return None
        self.top -= 1
        x = self.data[self.top]
        self.data[self.top] = None
        return x

    def peek(self):
        return self.data[self.top - 1] if self.top else None

    def is_empty(self):
        return self.top == 0

    def is_full(self):
        return self.top == len(self.data)

    def size(self):
        return self.top
