from typing import List, Optional
from core.structures import ListNode, TreeNode


class MyQueue:
    def __init__(self):
        self.inbox = []
        self.outbox = []

    def push(self, x):
        self.inbox.append(x)

    def _shift(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())

    def pop(self):
        self._shift()
        return self.outbox.pop() if self.outbox else None

    def peek(self):
        self._shift()
        return self.outbox[-1] if self.outbox else None

    def empty(self):
        return not self.inbox and not self.outbox

    def size(self):
        return len(self.inbox) + len(self.outbox)
