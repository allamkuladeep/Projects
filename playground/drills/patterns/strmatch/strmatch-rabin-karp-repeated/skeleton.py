from typing import List, Optional
from core.structures import ListNode, TreeNode
CODE = {"A": 0, "C": 1, "G": 2, "T": 3}
def repeated_substrings(s: str, k: int) -> List[str]:
    n = len(s)
    if k > n:
        return []
    high = 4 ** (k - 1)
    h = 0
    for i in range(k):
        h = h * 4 + CODE[s[i]]
    seen = {h}
    rep = set()
    for i in range(k, n):
        # TODO: roll h: drop s[i - k] (worth CODE[s[i - k]] * high), shift by 4, add CODE[s[i]]
        if h in seen:
            rep.add(s[i - k + 1:i + 1])
        seen.add(h)
    return sorted(rep)
