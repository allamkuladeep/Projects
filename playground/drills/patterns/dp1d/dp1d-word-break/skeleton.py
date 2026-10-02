from typing import List, Optional
from core.structures import ListNode, TreeNode


def word_break(s: str, words: List[str]) -> bool:
    wordset = set(words)
    lengths = sorted({len(w) for w in words})
    ok = [False] * (len(s) + 1)
    ok[0] = True                      # the empty prefix
    for i in range(1, len(s) + 1):
        for L in lengths:
            if L > i:
                break
            # TODO: ok[i] becomes True when ok[i - L] holds and s[i - L:i] is a word
            raise NotImplementedError("TODO: try ending the prefix of length i with a word of length L")
    return ok[len(s)]
