# Network delay time

**Medium** · Dijkstra / weighted shortest path — lazy-deletion min-heap of (dist, node)

## Goal
A signal is sent from node `k`. Return the time until every node has received it, or `-1` if some node is unreachable.
Practise the standard heap-based Dijkstra with stale-entry skipping.

## Contract
`network_delay_time(times: List[List[int]], n: int, k: int) -> int`
- Nodes are `1..n`. `times[i] = [u, v, w]` is a directed edge `u â†’ v` taking `w` time; `(u, v)` pairs are distinct.
- Return the maximum shortest-path distance from `k`, or `-1` if some node cannot be reached.

## Edge cases
- `n = 1` returns `0`.
- Zero-weight edges.
- An unreachable node makes the answer `-1`.

## Examples
`times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2` â†’ `2`.
`times = [[1,2,1]], n = 2, k = 2` â†’ `-1`.

## Constraints
- `1 <= n <= 300`, `0 <= len(times) <= 1200`, `0 <= w <= 100`

## Target complexity
Time O(E log V), space O(V + E).
