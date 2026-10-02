from typing import List, Optional
from core.structures import ListNode, TreeNode
def min_window(s: str, t: str) -> str:
    need = {}
    for ch in t:
        need[ch] = need.get(ch, 0) + 1
    missing = len(t)
    l = 0
    best_l, best_len = 0, len(s) + 1
    for r, ch in enumerate(s):
        if need.get(ch, 0) > 0:
            missing -= 1
        need[ch] = need.get(ch, 0) - 1
        if missing == 0:
            while need[s[l]] < 0:
                need[s[l]] += 1
                l += 1
            if r - l + 1 < best_len:
                best_l, best_len = l, r - l + 1
            need[s[l]] += 1
            missing += 1
            l += 1
    return s[best_l:best_l + best_len] if best_len <= len(s) else ""
