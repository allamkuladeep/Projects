from typing import List, Optional
from core.structures import ListNode, TreeNode


class RecentList:
    def __init__(self, capacity: int):
        """Empty list holding at most capacity keys."""
        pass

    def touch(self, key: int) -> Optional[int]:
        """Mark key most recent (insert if new). Return the evicted key if capacity was exceeded, else None."""
        pass

    def remove(self, key: int) -> bool:
        """Delete key; False if absent."""
        pass

    def items(self) -> List[int]:
        """Keys from most to least recent."""
        pass

    def size(self) -> int:
        pass
