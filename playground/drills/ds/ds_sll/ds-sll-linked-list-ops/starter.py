from typing import List, Optional
from core.structures import ListNode, TreeNode


class SinglyLinkedList:
    def __init__(self):
        """Empty list (tip: a dummy ListNode before the head, plus a tail pointer and a size counter)."""
        pass

    def insert_head(self, x: int) -> None:
        pass

    def insert_tail(self, x: int) -> None:
        pass

    def insert_at(self, i: int, x: int) -> bool:
        """Insert x so it lands at index i (0 <= i <= size). False if i is invalid."""
        pass

    def delete_value(self, x: int) -> bool:
        """Remove the first node with value x. False if absent."""
        pass

    def delete_index(self, i: int) -> Optional[int]:
        """Remove the node at index i (0 <= i < size) and return its value, else None."""
        pass

    def search(self, x: int) -> int:
        """Index of the first node with value x, or -1."""
        pass

    def to_list(self) -> List[int]:
        """Values from head to tail."""
        pass

    def size(self) -> int:
        pass
