from typing import List, Optional
from core.structures import ListNode, TreeNode


class MinStack:
    def __init__(self):
        self.vals = []
        self.mins = []

    def push(self, x):
        self.vals.append(x)
        self.mins.append(x if not self.mins else min(x, self.mins[-1]))

    def pop(self):
        if not self.vals:
            return None
        self.mins.pop()
        return self.vals.pop()

    def top(self):
        return self.vals[-1] if self.vals else None

    def get_min(self):
        return self.mins[-1] if self.mins else None

    def size(self):
        return len(self.vals)
