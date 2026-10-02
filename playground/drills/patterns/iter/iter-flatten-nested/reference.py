from typing import List, Optional
from core.structures import ListNode, TreeNode
class NestedIterator:
    def __init__(self, nested: list):
        self._stack = [iter(nested)]
        self._ready = False
        self._nxt = None
    def has_next(self) -> bool:
        while not self._ready and self._stack:
            try:
                x = next(self._stack[-1])
            except StopIteration:
                self._stack.pop()
                continue
            if isinstance(x, list):
                self._stack.append(iter(x))
            else:
                self._nxt = x
                self._ready = True
        return self._ready
    def next(self) -> Optional[int]:
        if not self.has_next():
            return None
        self._ready = False
        return self._nxt
