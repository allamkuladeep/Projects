from typing import List, Optional
from core.structures import ListNode, TreeNode


class RingBuffer:
    def __init__(self, k: int):
        """Empty buffer with k slots."""
        pass

    def write(self, x: int) -> Optional[int]:
        """Append x; when full, overwrite and return the oldest item, else return None."""
        pass

    def read(self) -> Optional[int]:
        """Remove and return the oldest item; None when empty."""
        pass

    def size(self) -> int:
        pass

    def snapshot(self) -> List[int]:
        """Items from oldest to newest."""
        pass
