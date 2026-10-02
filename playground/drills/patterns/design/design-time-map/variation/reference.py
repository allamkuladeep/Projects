from typing import List, Optional
from core.structures import ListNode, TreeNode
from bisect import bisect_left, bisect_right
class TimeMapAnyOrder:
    def __init__(self):
        self._times = {}
        self._vals = {}
    def set(self, key: str, value: str, timestamp: int) -> None:
        times = self._times.setdefault(key, [])
        vals = self._vals.setdefault(key, [])
        i = bisect_left(times, timestamp)
        if i < len(times) and times[i] == timestamp:
            vals[i] = value
        else:
            times.insert(i, timestamp)
            vals.insert(i, value)
    def get(self, key: str, timestamp: int) -> str:
        times = self._times.get(key, [])
        i = bisect_right(times, timestamp) - 1
        return self._vals[key][i] if i >= 0 else ""
