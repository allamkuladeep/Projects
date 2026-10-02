from typing import List, Optional
from core.structures import ListNode, TreeNode
class TicTacToe:
    def __init__(self, n: int):
        self.n = n
        self.rows = [0] * n
        self.cols = [0] * n
        self.diag = 0
        self.anti = 0
    def move(self, row: int, col: int, player: int) -> int:
        d = 1 if player == 1 else -1
        self.rows[row] += d
        self.cols[col] += d
        # TODO: update self.diag when row == col and self.anti when row + col == n - 1
        # TODO: return player if any touched counter has absolute value n, else 0
        return 0
