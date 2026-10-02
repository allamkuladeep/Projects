from typing import List, Optional
from core.structures import ListNode, TreeNode
def _rev(a: List[str], i: int, j: int) -> None:
    while i < j:
        a[i], a[j] = a[j], a[i]
        i += 1
        j -= 1
def reverse_words_inplace(chars: List[str]) -> None:
    n = len(chars)
    _rev(chars, 0, n - 1)
    start = 0
    for k in range(n + 1):
        if k == n or chars[k] == " ":
            _rev(chars, start, k - 1)
            start = k + 1
