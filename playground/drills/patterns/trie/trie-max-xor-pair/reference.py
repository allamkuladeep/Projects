from typing import List, Optional
from core.structures import ListNode, TreeNode
BITS = 16


def find_maximum_xor(nums: List[int]) -> int:
    trie = [[0, 0]]
    for x in nums:
        node = 0
        for b in range(BITS - 1, -1, -1):
            bit = (x >> b) & 1
            if trie[node][bit] == 0:
                trie.append([0, 0])
                trie[node][bit] = len(trie) - 1
            node = trie[node][bit]
    best = 0
    for x in nums:
        node, cur = 0, 0
        for b in range(BITS - 1, -1, -1):
            bit = (x >> b) & 1
            if trie[node][1 - bit]:
                cur |= 1 << b
                node = trie[node][1 - bit]
            else:
                node = trie[node][bit]
        best = max(best, cur)
    return best
