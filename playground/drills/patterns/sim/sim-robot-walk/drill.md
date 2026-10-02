# Walking robot with obstacles
**Medium** · Simulation / game board — direction vectors, turn arithmetic, obstacle set
## Goal
A robot starts at `(0, 0)` facing north. Command `-2` turns left 90°, `-1` turns right 90°, and
`1..9` moves forward that many units one at a time, stopping early if the next square is an
obstacle. Return the maximum squared distance `x^2 + y^2` from the origin reached at any point.
## Contract
`robot_sim(commands: List[int], obstacles: List[List[int]]) -> int`
- An obstacle blocks only the square it occupies; the robot stays put and continues with the next command.
## Edge cases
- No commands returns `0`.
- An obstacle right in front of the robot (the move does nothing).
- Turning on the spot several times.
## Examples
`commands = [4, -1, 3], obstacles = []` → `25` (ends at `(3, 4)`).
`commands = [4, -1, 4, -2, 4], obstacles = [[2, 4]]` → `65` (blocked at `(1, 4)`, then reaches `(1, 8)`).
## Constraints
- `0 <= len(commands) <= 1000`, each command in `{-2, -1, 1, ..., 9}`
- `0 <= len(obstacles) <= 1000`, `-100 <= x, y <= 100`, no obstacle at `(0, 0)`
## Target complexity
Time O(total steps + obstacles), space O(obstacles).
