from typing import List, Optional
from core.structures import ListNode, TreeNode
def game_of_life(board: List[List[int]]) -> None:
    m, n = len(board), len(board[0])
    for r in range(m):
        for c in range(n):
            live = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if (dr or dc) and 0 <= r + dr < m and 0 <= c + dc < n:
                        live += board[r + dr][c + dc] & 1
            # TODO: decide the next state from (board[r][c] & 1, live) and store it in bit 1
            nxt = 0
            board[r][c] |= nxt << 1
    for r in range(m):
        for c in range(n):
            board[r][c] >>= 1
