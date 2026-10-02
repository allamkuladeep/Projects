from typing import List, Optional
from core.structures import ListNode, TreeNode
def length_of_longest_substring(s: str) -> int:
    last = {}
    l = best = 0
    for r, ch in enumerate(s):
        if last.get(ch, -1) >= l:
            l = last[ch] + 1
        last[ch] = r
        if r - l + 1 > best:
            best = r - l + 1
    return best
