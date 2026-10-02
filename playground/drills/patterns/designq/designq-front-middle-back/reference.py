from typing import List, Optional
from core.structures import ListNode, TreeNode

from collections import deque


class FrontMiddleBackQueue:
    def __init__(self) -> None:
        self.left = deque()
        self.right = deque()    # invariant: len(right) in (len(left), len(left) + 1)

    def _balance(self) -> None:
        if len(self.left) > len(self.right):
            self.right.appendleft(self.left.pop())
        elif len(self.right) > len(self.left) + 1:
            self.left.append(self.right.popleft())

    def push_front(self, x: int) -> None:
        self.left.appendleft(x)
        self._balance()

    def push_middle(self, x: int) -> None:
        if len(self.right) > len(self.left):
            self.left.append(x)
        else:
            self.right.appendleft(x)
        self._balance()

    def push_back(self, x: int) -> None:
        self.right.append(x)
        self._balance()

    def pop_front(self) -> int:
        if not self.right:
            return -1
        x = self.left.popleft() if self.left else self.right.popleft()
        self._balance()
        return x

    def pop_middle(self) -> int:
        if not self.right:
            return -1
        x = self.left.pop() if len(self.left) == len(self.right) else self.right.popleft()
        self._balance()
        return x

    def pop_back(self) -> int:
        if not self.right:
            return -1
        x = self.right.pop()
        self._balance()
        return x
