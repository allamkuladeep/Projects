from typing import List, Optional
from core.structures import ListNode, TreeNode
from bisect import bisect_right
class SnapshotArray:
    def __init__(self, length: int):
        self.snap_id = 0
        self.hist = [[[0], [0]] for _ in range(length)]
    def set(self, index: int, val: int) -> None:
        ids, vals = self.hist[index]
        if ids[-1] == self.snap_id:
            vals[-1] = val
        else:
            ids.append(self.snap_id)
            vals.append(val)
    def snap(self) -> int:
        self.snap_id += 1
        return self.snap_id - 1
    def get(self, index: int, snap_id: int) -> int:
        ids, vals = self.hist[index]
        return vals[bisect_right(ids, snap_id) - 1]
