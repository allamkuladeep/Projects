from typing import List, Optional
from core.structures import ListNode, TreeNode


class CustomStack:
    def __init__(self, max_size):
        self.cap = max_size
        self.data = []
        self.inc = []

    def push(self, x):
        if len(self.data) < self.cap:
            self.data.append(x)
            self.inc.append(0)

    def pop(self):
        if not self.data:
            return -1
        i = len(self.data) - 1
        add = self.inc.pop()
        if i > 0:
            self.inc[i - 1] += add
        return self.data.pop() + add

    def increment(self, k, val):
        m = min(k, len(self.data))
        if m > 0:
            self.inc[m - 1] += val
