from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def numIslands(self, grid):
        m, n = len(grid), len(grid[0]); cnt = 0
        def sink(i, j):
            st = [(i, j)]; grid[i][j] = '0'
            while st:
                x, y = st.pop()
                for a, b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                    if 0 <= a < m and 0 <= b < n and grid[a][b] == '1':
                        grid[a][b] = '0'; st.append((a, b))
        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1': cnt += 1; sink(i, j)
        return cnt
