# Reconstruct itinerary

**Hard** · Advanced graph (bipartite, MST, bridges, Euler) — Hierholzer with lexicographic neighbour order

## Goal
Use every ticket exactly once, starting from `"JFK"`, and return the itinerary that is smallest in lexical order among all valid ones.
Hierholzer again; visiting neighbours in sorted order makes the answer unique.

## Contract
`find_itinerary(tickets: List[List[str]]) -> List[str]`
- `tickets[i] = [from, to]`, airport codes of 3 uppercase letters. At least one valid itinerary from `"JFK"` exists.
- Return the `len(tickets) + 1` airports in visiting order.

## Edge cases
- Repeated identical tickets.
- The lexically smallest first hop can be a dead end; Hierholzer handles it.

## Examples
`tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]` → `["JFK","MUC","LHR","SFO","SJC"]`.
`tickets = [["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]]` → `["JFK","ATL","JFK","SFO","ATL","SFO"]`.

## Constraints
- `1 <= len(tickets) <= 300`

## Target complexity
Time O(E log E), space O(E).
