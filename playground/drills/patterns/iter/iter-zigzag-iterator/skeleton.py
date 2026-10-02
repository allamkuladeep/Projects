from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque
class ZigzagIterator:
    def __init__(self, v1: List[int], v2: List[int]):
        self._q = deque((v, 0) for v in (v1, v2) if v)
    def next(self) -> Optional[int]:
        if not self._q:
            return None
        v, i = self._q.popleft()
        # TODO: if v has values after index i, push (v, i + 1) to the back of the queue
        return v[i]
    def has_next(self) -> bool:
        return bool(self._q)
