from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

import bisect
from collections import defaultdict
class TimeMap:
    def __init__(self): self.ts = defaultdict(list); self.vals = defaultdict(list)
    def set(self, key, value, timestamp):
        self.ts[key].append(timestamp); self.vals[key].append(value)
    def get(self, key, timestamp):
        i = bisect.bisect_right(self.ts[key], timestamp)
        return self.vals[key][i-1] if i else ""
