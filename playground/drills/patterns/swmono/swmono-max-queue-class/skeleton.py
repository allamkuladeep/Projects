from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque
class MaxQueue:
    def __init__(self):
        self._q = deque()
        self._max = deque()     # non-increasing from front to back
    def push(self, x: int) -> None:
        self._q.append(x)
        # TODO: before appending, pop values smaller than x from the back of self._max
        self._max.append(x)
    def pop(self) -> Optional[int]:
        if not self._q:
            return None
        v = self._q.popleft()
        if v == self._max[0]:
            self._max.popleft()
        return v
    def get_max(self) -> Optional[int]:
        return self._max[0] if self._max else None
