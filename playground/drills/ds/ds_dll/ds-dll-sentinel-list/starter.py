from typing import List, Optional
from core.structures import ListNode, TreeNode


class DoublyLinkedList:
    def __init__(self):
        """Empty list. Tip: head/tail sentinel nodes linked to each other, plus a dict key -> node."""
        pass

    def insert_head(self, key: int) -> bool:
        """Add key at the front; False (and no change) if key is already present."""
        pass

    def insert_tail(self, key: int) -> bool:
        """Add key at the back; False (and no change) if key is already present."""
        pass

    def delete(self, key: int) -> bool:
        """Unlink the node holding key; False if absent."""
        pass

    def to_list(self) -> List[int]:
        """Keys front to back."""
        pass

    def to_list_reverse(self) -> List[int]:
        """Keys back to front, following prev pointers."""
        pass

    def size(self) -> int:
        pass
