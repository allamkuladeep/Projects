from typing import List, Optional
from core.structures import ListNode, TreeNode
def find_anagrams(s: str, p: str) -> List[int]:
    m = len(p)
    res = []
    if m > len(s):
        return res
    need = [0] * 26
    win = [0] * 26
    for ch in p:
        need[ord(ch) - 97] += 1
    for i, ch in enumerate(s):
        win[ord(ch) - 97] += 1          # s[i] enters the window
        if i >= m:
            # TODO: s[i - m] just left the window -- decrement its count
            pass
        if i >= m - 1 and win == need:
            res.append(i - m + 1)
    return res
