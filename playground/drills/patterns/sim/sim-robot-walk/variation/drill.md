# Is the robot bounded in a circle?
**Medium** · Simulation / game board — one pass of the loop decides boundedness
## Goal
A robot at `(0, 0)` facing north repeats `instructions` forever: `G` moves one unit forward,
`L` turns left 90°, `R` turns right 90°. Return whether it stays within some circle.
The twist: simulate one pass only, then reason about the final position and heading.
## Contract
`is_robot_bounded(instructions: str) -> bool`
## Edge cases
- Only turns (always bounded).
- Ends at the origin facing north (bounded); ends elsewhere facing north (unbounded).
## Examples
`instructions = "GGLLGG"` → `true` (back at the origin).
`instructions = "GG"` → `false` (keeps walking north).
## Constraints
- `1 <= len(instructions) <= 2000`, characters in `G`, `L`, `R`
## Target complexity
Time O(n), space O(1).
