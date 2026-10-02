from typing import List, Optional
from core.structures import ListNode, TreeNode
def compress(s: str) -> str:
    out = []
    i, n = 0, len(s)
    while i < n:
        j = i
        while j < n and s[j] == s[i]:
            j += 1
        # TODO: append s[i], and str(j - i) when the run is longer than 1
        i = j
    return "".join(out)
