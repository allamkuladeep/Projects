from typing import List, Optional
from core.structures import ListNode, TreeNode
def flood_fill(image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
    R, C = len(image), len(image[0])
    start = image[sr][sc]
    if start == color:
        return image
    image[sr][sc] = color
    stack = [(sr, sc)]
    while stack:
        r, c = stack.pop()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < R and 0 <= nc < C and image[nr][nc] == start:
                image[nr][nc] = color
                stack.append((nr, nc))
    return image
