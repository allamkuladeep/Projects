from typing import List, Optional
from core.structures import ListNode, TreeNode
from bisect import bisect_right
class TimeMap:
    def __init__(self):
        self._times = {}
        self._vals = {}
    def set(self, key: str, value: str, timestamp: int) -> None:
        self._times.setdefault(key, []).append(timestamp)
        self._vals.setdefault(key, []).append(value)
    def get(self, key: str, timestamp: int) -> str:
        times = self._times.get(key, [])
        # TODO: i = index of the latest timestamp <= timestamp (bisect_right(times, timestamp) - 1)
        i = -1
        return self._vals[key][i] if i >= 0 else ""
