from typing import List, Optional
from core.structures import ListNode, TreeNode


def partition_labels(s: str) -> List[int]:
    last = {ch: i for i, ch in enumerate(s)}
    sizes = []
    start = end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            # TODO: close the part s[start..i]: record its size and start the next part at i + 1
            raise NotImplementedError("TODO: close the current part")
    return sizes
