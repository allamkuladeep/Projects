from typing import List, Optional
from core.structures import ListNode, TreeNode
def check_inclusion(p: str, s: str) -> bool:
    m = len(p)
    if m > len(s):
        return False
    need = [0] * 26
    win = [0] * 26
    for ch in p:
        need[ord(ch) - 97] += 1
    for i, ch in enumerate(s):
        win[ord(ch) - 97] += 1
        if i >= m:
            win[ord(s[i - m]) - 97] -= 1
        if i >= m - 1 and win == need:
            return True
    return False
