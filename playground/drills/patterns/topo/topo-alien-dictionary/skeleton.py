from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque


def alien_order(words: List[str]) -> str:
    letters = sorted(set("".join(words)))
    adj = {c: set() for c in letters}
    indeg = {c: 0 for c in letters}
    for w1, w2 in zip(words, words[1:]):
        for a, b in zip(w1, w2):
            if a != b:
                # TODO: add the edge a -> b once (update indeg), then stop scanning this pair
                raise NotImplementedError("TODO: record the constraint a < b")
        else:
            if len(w1) > len(w2):
                return ""               # a word before its own prefix
    q = deque(c for c in letters if indeg[c] == 0)
    order = []
    while q:
        c = q.popleft()
        order.append(c)
        for d in sorted(adj[c]):
            indeg[d] -= 1
            if indeg[d] == 0:
                q.append(d)
    return "".join(order) if len(order) == len(letters) else ""
