from typing import List, Optional
from core.structures import ListNode, TreeNode

from collections import deque


class QueueStack:
    def __init__(self) -> None:
        self.q = deque()

    def push(self, x: int) -> None:
        self.q.append(x)
        # TODO: move the len(self.q) - 1 older elements behind x (popleft + append)
        pass

    def pop(self) -> Optional[int]:
        return self.q.popleft() if self.q else None

    def top(self) -> Optional[int]:
        return self.q[0] if self.q else None

    def empty(self) -> bool:
        return not self.q
