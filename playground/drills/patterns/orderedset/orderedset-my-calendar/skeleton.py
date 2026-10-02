from typing import List, Optional
from core.structures import ListNode, TreeNode

import bisect


class MyCalendar:
    def __init__(self) -> None:
        self.starts = []
        self.ends = []

    def book(self, start: int, end: int) -> bool:
        i = bisect.bisect_right(self.starts, start)
        # TODO: refuse if the previous booking ends after start, or the next one starts before end
        ok = True
        if not ok:
            return False
        self.starts.insert(i, start)
        self.ends.insert(i, end)
        return True
