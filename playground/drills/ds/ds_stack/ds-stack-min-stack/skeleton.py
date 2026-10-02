from typing import List, Optional
from core.structures import ListNode, TreeNode


class MinStack:
    def __init__(self):
        self.vals = []
        self.mins = []                   # mins[i] == min(vals[:i + 1])

    def push(self, x):
        self.vals.append(x)
        # TODO: push the running minimum (x, or the previous minimum if that is smaller)
        raise NotImplementedError("TODO: maintain the min stack on push")

    def pop(self):
        if not self.vals:
            return None
        # TODO: pop the min stack too, so it stays aligned with vals
        return self.vals.pop()

    def top(self):
        return self.vals[-1] if self.vals else None

    def get_min(self):
        return self.mins[-1] if self.mins else None

    def size(self):
        return len(self.vals)
