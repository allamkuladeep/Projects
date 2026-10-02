from typing import List, Optional
from core.structures import ListNode, TreeNode


class MyQueue:
    def __init__(self):
        self.inbox = []                  # newest item on top
        self.outbox = []                 # oldest item on top

    def push(self, x):
        self.inbox.append(x)

    def _shift(self):
        if not self.outbox:
            # TODO: pop every item off inbox and push it onto outbox (this reverses the order)
            raise NotImplementedError("TODO: transfer inbox -> outbox")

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
