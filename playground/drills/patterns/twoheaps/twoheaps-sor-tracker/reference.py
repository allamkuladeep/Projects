from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


class _Worst:
    __slots__ = ("score", "name")

    def __init__(self, score, name):
        self.score, self.name = score, name

    def __lt__(self, other):
        if self.score != other.score:
            return self.score < other.score
        return self.name > other.name


class SORTracker:
    def __init__(self):
        self.top = []
        self.rest = []

    def add(self, name: str, score: int) -> None:
        heapq.heappush(self.top, _Worst(score, name))
        w = heapq.heappop(self.top)
        heapq.heappush(self.rest, (-w.score, w.name))

    def get(self) -> str:
        neg, name = heapq.heappop(self.rest)
        heapq.heappush(self.top, _Worst(-neg, name))
        return name
