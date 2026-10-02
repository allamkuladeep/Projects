# Path with minimum effort

**Medium** · Dijkstra / weighted shortest path — Dijkstra on grid cells with a max-of-steps path cost

## Goal
Move from the top-left to the bottom-right cell of a height map (4 directions). The effort of a route is the maximum absolute height difference between consecutive cells. Return the minimum effort.
Practise Dijkstra on an implicit grid graph with a minimax (bottleneck) cost.

## Contract
`minimum_effort_path(heights: List[List[int]]) -> int`
- Neighbours are the 4 cells up, down, left and right.

## Edge cases
- A `1 x 1` grid returns `0`.
- A long detour can beat a short steep route.

## Examples
`heights = [[1,2,2],[3,8,2],[5,3,5]]` â†’ `2` (route `1,3,5,3,5`).
`heights = [[1,2,3],[3,8,4],[5,3,5]]` â†’ `1`.

## Constraints
- `1 <= rows, cols <= 40`, `1 <= heights[i][j] <= 10^6`

## Target complexity
Time O(R C log(R C)), space O(R * C).
