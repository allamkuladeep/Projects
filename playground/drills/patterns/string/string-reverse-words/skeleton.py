from typing import List, Optional
from core.structures import ListNode, TreeNode
def reverse_words(s: str) -> str:
    words = []
    i = len(s) - 1
    while i >= 0:
        while i >= 0 and s[i] == " ":
            i -= 1
        if i < 0:
            break
        j = i
        while j >= 0 and s[j] != " ":
            j -= 1
        # TODO: the word is s[j + 1:i + 1]; add it to words
        i = j
    return " ".join(words)
