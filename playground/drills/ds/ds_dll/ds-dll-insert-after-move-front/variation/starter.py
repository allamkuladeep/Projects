from typing import List, Optional
from core.structures import ListNode, TreeNode


class DoublyLinkedList:
    def __init__(self):
        """Empty list with head/tail sentinels and a key -> node dict."""
        pass

    def insert_tail(self, key: int) -> bool:
        pass

    def insert_before(self, target: int, key: int) -> bool:
        """Insert key right before target; False if target is absent or key already present."""
        pass

    def move_to_back(self, key: int) -> bool:
        """Move key's node to the back; False if absent."""
        pass

    def pop_front(self) -> Optional[int]:
        """Remove and return the front key; None when empty."""
        pass

    def to_list(self) -> List[int]:
        pass

    def to_list_reverse(self) -> List[int]:
        pass
