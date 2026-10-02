from typing import List, Optional
from core.structures import ListNode, TreeNode

import heapq


class MaxStack:
    def __init__(self) -> None:
        self.stack = []         # (x, id) in push order
        self.heap = []          # (-x, -id): max value first, then most recent
        self.dead = set()       # ids removed through the other structure
        self.next_id = 0

    def push(self, x: int) -> None:
        self.stack.append((x, self.next_id))
        heapq.heappush(self.heap, (-x, -self.next_id))
        self.next_id += 1

    def _clean_stack(self):
        while self.stack and self.stack[-1][1] in self.dead:
            self.stack.pop()

    def _clean_heap(self):
        while self.heap and -self.heap[0][1] in self.dead:
            heapq.heappop(self.heap)

    def pop(self) -> Optional[int]:
        self._clean_stack()
        if not self.stack:
            return None
        x, i = self.stack.pop()
        self.dead.add(i)
        return x

    def top(self) -> Optional[int]:
        self._clean_stack()
        return self.stack[-1][0] if self.stack else None

    def peek_max(self) -> Optional[int]:
        self._clean_heap()
        return -self.heap[0][0] if self.heap else None

    def pop_max(self) -> Optional[int]:
        self._clean_heap()
        if not self.heap:
            return None
        # TODO: pop the heap top, mark its id dead so the stack skips it, return its value
        raise NotImplementedError("TODO: remove the maximum lazily")
