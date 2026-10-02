from typing import List, Optional
from core.structures import ListNode, TreeNode
def length_of_longest_substring(s: str) -> int:
    window = set()          # characters of s[l:r]
    l = best = 0
    for r, ch in enumerate(s):
        while ch in window:     # shrink until ch can enter
            window.discard(s[l])
            l += 1
        # TODO: add ch to the window, then update best with the window length r - l + 1
        pass
    return best
