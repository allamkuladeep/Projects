from typing import List, Optional
from core.structures import ListNode, TreeNode


def cycle_entry_and_length(nxt: List[int], start: int) -> List[int]:
    slow, fast = nxt[start], nxt[nxt[start]]
    while slow != fast:
        slow = nxt[slow]
        fast = nxt[nxt[fast]]
    slow = start
    while slow != fast:
        slow = nxt[slow]
        fast = nxt[fast]
    entry = slow
    length, cur = 1, nxt[entry]
    while cur != entry:
        cur = nxt[cur]
        length += 1
    return [entry, length]
