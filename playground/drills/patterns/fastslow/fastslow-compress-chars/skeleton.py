from typing import List, Optional
from core.structures import ListNode, TreeNode
def compress(chars: List[str]) -> None:
    n = len(chars)
    w = r = 0
    while r < n:
        c = chars[r]
        start = r
        while r < n and chars[r] == c:      # read the whole run
            r += 1
        chars[w] = c
        w += 1
        count = r - start
        if count > 1:
            # TODO: write the digits of count into chars[w], chars[w + 1], ..., advancing w
            pass
    del chars[w:]
