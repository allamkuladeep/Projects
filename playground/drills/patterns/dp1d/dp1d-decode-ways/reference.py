from typing import List, Optional
from core.structures import ListNode, TreeNode


MOD = 1_000_000_007


def num_decodings(s: str) -> int:
    two_back, one_back = 0, 1
    for i in range(1, len(s) + 1):
        ways = 0
        if s[i - 1] != "0":
            ways += one_back
        if i >= 2 and "10" <= s[i - 2:i] <= "26":
            ways += two_back
        two_back, one_back = one_back, ways % MOD
    return one_back
