# Nodes that lie on a directed cycle

**Medium** · Strongly connected components — SCC size (or a self-loop) decides cycle membership

## Goal
Return, in increasing order, every node that lies on at least one directed cycle.
Practise using SCCs as a cycle oracle: inside a component of size 2 or more, every node is on a cycle.

## Contract
`nodes_on_cycles(n: int, edges: List[List[int]]) -> List[int]`
- Nodes are `0..n-1`; `[u, v]` is a directed edge; a self-loop `[x, x]` is a cycle of length 1.
- Return the nodes sorted ascending.

## Edge cases
- A DAG returns `[]`.
- A node that only points into a cycle is not on it.

## Examples
`n = 5, edges = [[0,1],[1,2],[2,0],[2,3],[3,3]]` → `[0,1,2,3]`.
`n = 3, edges = [[0,1],[1,2]]` → `[]`.

## Constraints
- `1 <= n <= 2000`, `0 <= len(edges) <= 4002`

## Target complexity
Time O(V + E), space O(V + E).
