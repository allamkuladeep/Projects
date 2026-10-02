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
        # TODO: recolour and push every in-bounds neighbour that still has the start colour
        raise NotImplementedError("TODO: expand (r, c)")
    return image
