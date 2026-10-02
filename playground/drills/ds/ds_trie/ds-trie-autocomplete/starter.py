from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


class Autocomplete:
    def __init__(self) -> None:
        """Empty trie with a per-word count."""
        pass

    def insert(self, word: str) -> None:
        """Record one more occurrence of word."""
        pass

    def suggest(self, prefix: str, k: int) -> List[str]:
        """Up to k stored words starting with prefix, by count desc, then alphabetically."""
        pass
