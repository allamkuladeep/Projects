from typing import List, Optional
from core.structures import ListNode, TreeNode


def word_break(s: str, words: List[str]) -> bool:
    wordset = set(words)
    lengths = sorted({len(w) for w in words})
    ok = [False] * (len(s) + 1)
    ok[0] = True
    for i in range(1, len(s) + 1):
        for L in lengths:
            if L > i:
                break
            if ok[i - L] and s[i - L:i] in wordset:
                ok[i] = True
                break
    return ok[len(s)]
