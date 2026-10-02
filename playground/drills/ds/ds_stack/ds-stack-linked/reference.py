from typing import List, Optional
from core.structures import ListNode, TreeNode


class LinkedStack:
    def __init__(self):
        self.head = None
        self.n = 0

    def push(self, x):
        self.head = ListNode(x, self.head)
        self.n += 1

    def pop(self):
        if self.head is None:
            return None
        x = self.head.val
        self.head = self.head.next
        self.n -= 1
        return x

    def peek(self):
        return None if self.head is None else self.head.val

    def size(self):
        return self.n

    def is_empty(self):
        return self.head is None
