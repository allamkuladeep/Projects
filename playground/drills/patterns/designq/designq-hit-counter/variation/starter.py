from typing import List, Optional
from core.structures import ListNode, TreeNode


class Logger:
    def __init__(self) -> None:
        pass

    def should_print(self, timestamp: int, message: str) -> bool:
        """True if message was not printed in the last 10 seconds."""
        pass
