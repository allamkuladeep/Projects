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
        n = self.n
        self.rows[row] += d
        self.cols[col] += d
        if row == col:
            self.diag += d
        if row + col == n - 1:
            self.anti += d
        if n in (abs(self.rows[row]), abs(self.cols[col]), abs(self.diag), abs(self.anti)):
            return player
        return 0
