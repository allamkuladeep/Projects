# Cheapest flights within K stops

**Medium** · Dijkstra / weighted shortest path — bounded Bellman-Ford: one relaxation round per allowed flight

## Goal
Return the cheapest price from `src` to `dst` using at most `k` stops (k + 1 flights), or `-1`.
Practise the "k-stops = Bellman-Ford" variant: plain Dijkstra can discard a cheaper-but-longer route that is needed later.

## Contract
`find_cheapest_price(n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int`
- Cities are `0..n-1`; `flights[i] = [u, v, price]` is a directed flight; `(u, v)` pairs are distinct; `src != dst`.

## Edge cases
- `k = 0` allows only a direct flight.
- The cheapest route overall may need too many stops.
- No route returns `-1`.

## Examples
`n = 4, flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src = 0, dst = 3, k = 1` â†’ `700`.
`n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 0` â†’ `500`.

## Constraints
- `2 <= n <= 60`, `0 <= len(flights) <= 300`, `1 <= price <= 1000`, `0 <= k < n`

## Target complexity
Time O(k * E), space O(V).
