from typing import List, Optional
from core.structures import ListNode, TreeNode


def step(x: int) -> int:
    total = 0
    while x:
        x, d = divmod(x, 10)
        total += d * d
    return total


def is_happy(n: int) -> bool:
    slow, fast = n, step(n)
    while fast != 1 and slow != fast:
        slow = step(slow)
        fast = step(step(fast))
    return fast == 1
