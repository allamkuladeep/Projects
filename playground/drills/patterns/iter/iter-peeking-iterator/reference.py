from typing import List, Optional
from core.structures import ListNode, TreeNode
class PeekingIterator:
    def __init__(self, nums: List[int]):
        self._it = iter(nums)
        self._has = False
        self._nxt = None
        self._fill()
    def _fill(self) -> None:
        try:
            self._nxt = next(self._it)
            self._has = True
        except StopIteration:
            self._nxt = None
            self._has = False
    def next(self) -> Optional[int]:
        if not self._has:
            return None
        v = self._nxt
        self._fill()
        return v
    def peek(self) -> Optional[int]:
        return self._nxt
    def has_next(self) -> bool:
        return self._has
