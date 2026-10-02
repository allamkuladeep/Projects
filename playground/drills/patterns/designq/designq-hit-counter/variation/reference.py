from typing import List, Optional
from core.structures import ListNode, TreeNode

from collections import deque


class Logger:
    WINDOW = 10

    def __init__(self) -> None:
        self.last = {}          # message -> time of its last print
        self.q = deque()        # (time, message) of prints, oldest first

    def should_print(self, timestamp: int, message: str) -> bool:
        while self.q and self.q[0][0] <= timestamp - self.WINDOW:
            t, m = self.q.popleft()
            if self.last.get(m) == t:
                del self.last[m]
        if message in self.last:
            return False
        self.last[message] = timestamp
        self.q.append((timestamp, message))
        return True
