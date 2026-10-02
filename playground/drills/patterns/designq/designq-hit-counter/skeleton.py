from typing import List, Optional
from core.structures import ListNode, TreeNode

from collections import deque


class HitCounter:
    WINDOW = 300

    def __init__(self) -> None:
        self.q = deque()        # [timestamp, count], oldest first
        self.total = 0

    def _expire(self, t: int) -> None:
        while self.q and self.q[0][0] <= t - self.WINDOW:
            # TODO: drop the oldest bucket and subtract its count from the total
            raise NotImplementedError("TODO: expire the front bucket")

    def hit(self, timestamp: int) -> None:
        self._expire(timestamp)
        if self.q and self.q[-1][0] == timestamp:
            self.q[-1][1] += 1
        else:
            self.q.append([timestamp, 1])
        self.total += 1

    def get_hits(self, timestamp: int) -> int:
        self._expire(timestamp)
        return self.total
