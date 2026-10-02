# Minimum work sessions

**Medium** · Bitmask / memoized state DP — lexicographic (sessions, used time) per mask

## Goal
Each task takes `tasks[i]` hours and must be done inside one work session of at most `session_time` hours. Tasks can be done in any order. Return the minimum number of sessions.
Practise a mask DP whose value is a pair compared lexicographically.

## Contract
`min_sessions(tasks: List[int], session_time: int) -> int`

- `max(tasks) <= session_time`, so every task fits in a session.

## Edge cases
- A single task returns `1`.
- All tasks fit in one session returns `1`.
- Every task equals `session_time` returns `n`.

## Examples
`tasks = [1, 2, 3], session_time = 3` → `2` (`[1, 2]` and `[3]`).

`tasks = [3, 1, 3, 1, 1], session_time = 8` → `2`.

## Constraints
- `1 <= len(tasks) <= 13`
- `1 <= tasks[i] <= session_time <= 15`

## Target complexity
Time O(2^n * n), space O(2^n).
