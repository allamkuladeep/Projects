from typing import List, Optional
from core.structures import ListNode, TreeNode
def longest_k_distinct(s: str, k: int) -> int:
    freq = {}
    l = best = 0
    for r, ch in enumerate(s):
        freq[ch] = freq.get(ch, 0) + 1
        while len(freq) > k:
            left = s[l]
            freq[left] -= 1
            if freq[left] == 0:
                del freq[left]
            l += 1
        if r - l + 1 > best:
            best = r - l + 1
    return best
