# Return a 2-colouring

**Medium** · Advanced graph (bipartite, MST, bridges, Euler) — BFS 2-colouring that reports the witness

## Goal
Return a colour (`0` or `1`) for every node so that every edge joins different colours, or `[]` if that is impossible.
Same 2-colouring BFS; many colourings are valid, so a checker verifies yours.

## Contract
`two_coloring(n: int, edges: List[List[int]]) -> List[int]`
- Nodes are `0..n-1`; edges are undirected, with no self-loops or duplicates.
- Any valid colouring is accepted. Return `[]` when the graph is not bipartite.

## Edge cases
- No edges: any colouring works.
- An odd cycle anywhere returns `[]`.

## Examples
`n = 4, edges = [[0,1],[1,2],[2,3],[3,0]]` → `[0,1,0,1]` (`[1,0,1,0]` is also accepted).
`n = 3, edges = [[0,1],[1,2],[2,0]]` → `[]`.

## Constraints
- `1 <= n <= 2000`, `0 <= len(edges) <= 4001`

## Target complexity
Time O(V + E), space O(V + E).
