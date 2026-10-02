from typing import List, Optional
from core.structures import ListNode, TreeNode


class WordCounter:
    def __init__(self) -> None:
        """Empty multiset of words."""
        pass

    def insert(self, word: str) -> None:
        """Add one copy of word."""
        pass

    def count_equal(self, word: str) -> int:
        """Number of stored copies of word."""
        pass

    def count_prefix(self, prefix: str) -> int:
        """Number of stored words (with multiplicity) that start with prefix."""
        pass

    def erase(self, word: str) -> None:
        """Remove one copy of word; do nothing if it is not stored."""
        pass
