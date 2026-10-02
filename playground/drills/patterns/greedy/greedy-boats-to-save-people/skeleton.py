from typing import List, Optional
from core.structures import ListNode, TreeNode


def num_rescue_boats(people: List[int], limit: int) -> int:
    people.sort()
    l, r = 0, len(people) - 1
    boats = 0
    while l <= r:
        if people[l] + people[r] <= limit:
            # TODO: the lightest person fits with the heaviest -- let them board too
            pass
        r -= 1                      # the heaviest person boards either way
        boats += 1
    return boats
