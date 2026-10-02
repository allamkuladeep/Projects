from typing import List, Optional
from core.structures import ListNode, TreeNode


class LinkedStack:
    def __init__(self):
        self.head = None                 # top of the stack
        self.n = 0

    def push(self, x):
        # TODO: make a new ListNode the head, pointing at the old head; grow n
        raise NotImplementedError("TODO: push a new head node")

    def pop(self):
        if self.head is None:
            return None
        # TODO: read the head's value, advance head to head.next, shrink n, return the value
        raise NotImplementedError("TODO: pop the head node")

    def peek(self):
        return None if self.head is None else self.head.val

    def size(self):
        return self.n

    def is_empty(self):
        return self.head is None
