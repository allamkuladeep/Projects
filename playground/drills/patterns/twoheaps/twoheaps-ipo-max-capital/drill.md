# IPO: maximize capital with k projects

**Hard** · Two Heaps / running median — a capital min-heap feeding a profit max-heap

## Goal
You start with capital `w` and may finish at most `k` distinct projects. Project `i` needs `capital[i]` to start and adds `profits[i]` to your capital when done (the requirement is not spent). Return the largest final capital.
Practise the two-heap hand-off: projects move from a "locked" heap ordered by requirement into an "available" heap ordered by profit.

## Contract
`find_maximized_capital(k: int, w: int, profits: List[int], capital: List[int]) -> int`
- `len(profits) == len(capital)`; each project can be done at most once.

## Edge cases
- No project is affordable at the start: return `w`.
- `k` larger than the number of affordable projects: stop when nothing is affordable.
- Zero-profit projects.
- Several projects with the same requirement or profit.

## Examples
`k = 2, w = 0, profits = [1, 2, 3], capital = [0, 1, 1]` → `4`.
Only project 0 is affordable; after it `w = 1`, so the best of projects 1 and 2 (profit 3) gives `4`.
`k = 1, w = 0, profits = [5], capital = [1]` → `0`.

## Constraints
- `1 <= len(profits) <= 5000`, `1 <= k <= len(profits)`
- `0 <= w <= 100`, `0 <= profits[i] <= 10^4`, `0 <= capital[i] <= 10^5`

## Target complexity
Time O((n + k) log n), space O(n).
