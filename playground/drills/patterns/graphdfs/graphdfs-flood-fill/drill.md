# Flood fill

**Easy** · Grid / Graph DFS & Flood Fill — DFS from one cell over same-coloured neighbours

## Goal
Recolour the 4-connected region of the starting pixel (all pixels with its colour reachable from it) to `color`, and return the image.
Practise single-source flood fill and the "already the target colour" guard.

## Contract
`flood_fill(image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]`
- Return the recoloured image (modifying `image` in place and returning it is fine). Neighbours are the 4 cells up, down, left and right.

## Edge cases
- `color` equals the starting colour: the image is unchanged.
- The region is a single pixel.
- The region spans the whole image.

## Examples
`image = [[1,1,1],[1,1,0],[1,0,1]], sr = 1, sc = 1, color = 2` → `[[2,2,2],[2,2,0],[2,0,1]]`.
`image = [[0,0,0],[0,0,0]], sr = 0, sc = 0, color = 0` → `[[0,0,0],[0,0,0]]`.

## Constraints
- `1 <= rows, cols <= 50`
- `0 <= image[i][j], color <= 3`

## Target complexity
Time O(R * C), space O(R * C).
