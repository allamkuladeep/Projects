from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import defaultdict


def find_itinerary(tickets: List[List[str]]) -> List[str]:
    adj = defaultdict(list)
    for a, b in sorted(tickets, reverse=True):
        adj[a].append(b)
    stack, path = ["JFK"], []
    while stack:
        while adj[stack[-1]]:
            stack.append(adj[stack[-1]].pop())
        path.append(stack.pop())
    return path[::-1]
