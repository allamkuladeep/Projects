# Task scheduler with cooldown

**Medium** · K-way merge / scheduling with heap — max-heap of counts plus a cooldown queue

## Goal
A CPU runs one task per time slot or idles. Two runs of the same task letter must be at least `n` slots apart (`n` other slots between them). Return the fewest slots needed to run every task.
Practise heap-driven scheduling: pick the most frequent ready task, park it until its cooldown ends.

## Contract
`least_interval(tasks: List[str], n: int) -> int`
- Each task is one uppercase letter `"A"`..`"Z"`; tasks may run in any order.

## Edge cases
- `n = 0`: the answer is `len(tasks)`.
- A single task letter: `(count - 1) * (n + 1) + 1`.
- Enough distinct letters that no idling is needed.
- Large `n` with few letters (long idle stretches).

## Examples
`tasks = ["A", "A", "A", "B", "B", "B"], n = 2` → `8` (`A B idle A B idle A B`).
`tasks = ["A", "A", "A", "B", "B", "B"], n = 0` → `6`.

## Constraints
- `1 <= len(tasks) <= 6000`
- `0 <= n <= 100`

## Target complexity
Time O(T log 26) for T tasks, space O(26).
