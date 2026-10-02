from typing import List, Optional
from core.structures import ListNode, TreeNode
class PeekingIterator:
    def __init__(self, nums: List[int]):
        self._it = iter(nums)
        self._has = False       # True when self._nxt holds the next value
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
        # TODO: remember the cached value, refill the cache with _fill(), return the remembered value
        raise NotImplementedError("TODO: return the cache and advance")
    def peek(self) -> Optional[int]:
        return self._nxt
    def has_next(self) -> bool:
        return self._has
