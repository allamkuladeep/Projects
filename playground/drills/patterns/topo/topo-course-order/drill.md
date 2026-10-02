# Course schedule order (Kahn's algorithm)

**Medium** · Topological Sort (Kahn / DFS colors) — indegree queue; leftovers mean a cycle

## Goal
Return an order in which all `num_courses` courses can be taken, or `[]` if the prerequisites contain a cycle.
Practise Kahn's topological sort, which builds the order and detects cycles in one pass.

## Contract
`find_order(num_courses: int, prerequisites: List[List[int]]) -> List[int]`
- Courses are `0..num_courses-1`. A pair `[a, b]` means `b` must be taken before `a`.
- Any valid order is accepted (a checker verifies it). Return `[]` when no order exists.

## Edge cases
- No prerequisites: any permutation of the courses is valid.
- A self-contained cycle anywhere makes the answer `[]`, even if other courses are fine.
- A single course returns `[0]`.

## Examples
`num_courses = 2, prerequisites = [[1,0]]` â†’ `[0,1]`.
`num_courses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]` â†’ `[0,1,2,3]` (`[0,2,1,3]` is also accepted).
`num_courses = 2, prerequisites = [[1,0],[0,1]]` â†’ `[]`.

## Constraints
- `1 <= num_courses <= 2000`, `0 <= len(prerequisites) <= 4000`, pairs distinct

## Target complexity
Time O(V + E), space O(V + E).
