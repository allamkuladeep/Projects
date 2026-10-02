from typing import List, Optional
from core.structures import ListNode, TreeNode


class Trie:
    def __init__(self) -> None:
        """Empty trie."""
        pass

    def insert(self, word: str) -> None:
        """Add word."""
        pass

    def search(self, word: str) -> bool:
        """True when word is stored."""
        pass

    def starts_with(self, prefix: str) -> bool:
        """True when some stored word starts with prefix."""
        pass

    def delete(self, word: str) -> bool:
        """Remove word and prune empty branches; True if it was present."""
        pass
