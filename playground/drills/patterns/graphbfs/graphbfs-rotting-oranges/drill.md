# Rotting oranges (multi-source BFS)

**Medium** · BFS shortest path (unweighted / multi-source) — seed the queue with every source, one BFS level per minute

## Goal
Each minute, every fresh orange (`1`) next to a rotten one (`2`) becomes rotten. Return the minutes until no fresh orange remains, or `-1` if that never happens.
Practise multi-source BFS: all sources start in the queue together.

## Contract
`oranges_rotting(grid: List[List[int]]) -> int`
- Cells: `0` empty, `1` fresh, `2` rotten. Neighbours are the 4 cells up, down, left and right.

## Edge cases
- No fresh oranges at the start returns `0`.
- A fresh orange with no path to any rotten orange makes the answer `-1`.
- No rotten oranges but some fresh ones returns `-1`.

## Examples
`grid = [[2,1,1],[1,1,0],[0,1,1]]` → `4`.
`grid = [[2,1,1],[0,1,1],[1,0,1]]` → `-1` (the bottom-left orange is never reached).

## Constraints
- `1 <= rows, cols <= 40`

## Target complexity
Time O(R * C), space O(R * C).
