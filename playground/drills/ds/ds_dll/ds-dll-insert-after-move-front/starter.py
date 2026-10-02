from typing import List, Optional
from core.structures import ListNode, TreeNode


class DoublyLinkedList:
    def __init__(self):
        """Empty list with head/tail sentinels and a key -> node dict."""
        pass

    def insert_tail(self, key: int) -> bool:
        """Append key; False if it is already present."""
        pass

    def insert_after(self, target: int, key: int) -> bool:
        """Insert key right after target; False if target is absent or key already present."""
        pass

    def move_to_front(self, key: int) -> bool:
        """Move key's node to the front; False if absent."""
        pass

    def to_list(self) -> List[int]:
        pass

    def to_list_reverse(self) -> List[int]:
        pass
