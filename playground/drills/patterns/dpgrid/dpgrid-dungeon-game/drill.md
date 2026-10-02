# Dungeon game: minimum starting health

**Hard** · Grid path DP — fill the table from the goal backwards

## Goal
A knight starts at the top-left and must reach the bottom-right moving only right or down. Each cell adds its value to his health (negative values hurt). Health must stay at least `1` at every moment, including on entering the first cell. Return the minimum starting health.
Practise a reverse grid DP: forward DP fails here because the best path depends on future cells.

## Contract
`calculate_minimum_hp(dungeon: List[List[int]]) -> int`

- Returns the smallest positive integer start health that lets some path survive.

## Edge cases
- A single non-negative cell returns `1`.
- A single negative cell `v` returns `1 - v`.
- Large rewards early followed by heavy damage later.

## Examples
`dungeon = [[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]` → `7` (path right, right, down, down).

`dungeon = [[0]]` → `1`.

## Constraints
- `1 <= rows, cols <= 150`
- `-1000 <= dungeon[r][c] <= 1000`

## Target complexity
Time O(m * n), space O(n).
