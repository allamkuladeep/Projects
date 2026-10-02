from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


class _Worst:
    """Heap key whose minimum is the WORST location: lowest score, then largest name."""
    __slots__ = ("score", "name")

    def __init__(self, score, name):
        self.score, self.name = score, name

    def __lt__(self, other):
        if self.score != other.score:
            return self.score < other.score
        return self.name > other.name


class SORTracker:
    def __init__(self):
        self.top = []       # the i-1 best so far; root = worst of them (_Worst keys)
        self.rest = []      # everything else; root = best of them: (-score, name)

    def add(self, name: str, score: int) -> None:
        heapq.heappush(self.top, _Worst(score, name))
        # TODO: move the worst of top into rest so top keeps exactly i-1 entries
        raise NotImplementedError("TODO: spill top's root into rest")

    def get(self) -> str:
        # TODO: move the best of rest into top and return its name
        raise NotImplementedError("TODO: promote rest's root")
