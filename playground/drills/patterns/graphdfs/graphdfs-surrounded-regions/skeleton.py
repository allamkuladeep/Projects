from typing import List, Optional
from core.structures import ListNode, TreeNode
def solve(board: List[List[str]]) -> None:
    R, C = len(board), len(board[0])
    stack = [(r, c) for r in range(R) for c in range(C)
             if (r in (0, R - 1) or c in (0, C - 1)) and board[r][c] == "O"]
    for r, c in stack:
        board[r][c] = "S"               # safe: connected to the border
    while stack:
        r, c = stack.pop()
        # TODO: mark every in-bounds "O" neighbour as "S" and push it
        raise NotImplementedError("TODO: expand (r, c) through O cells")
    for r in range(R):
        for c in range(C):
            board[r][c] = "O" if board[r][c] == "S" else "X"
