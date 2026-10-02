# Gas station: where to start the circuit

**Medium** · Greedy — one pass with a reset when the tank goes negative

## Goal
Stations `0..n-1` sit on a circle. Station `i` gives `gas[i]` fuel and driving from `i` to `i + 1` (wrapping) costs `cost[i]`. With an empty tank at the start, return the smallest starting station from which you can drive the full circle, or `-1`.
Practise the exchange-argument greedy: a failed stretch rules out every start inside it.

## Contract
`can_complete_circuit(gas: List[int], cost: List[int]) -> int`
- `len(gas) == len(cost)`; the tank may reach exactly `0`.
- If several starts work, return the smallest index.

## Edge cases
- One station: `0` if `gas[0] >= cost[0]`, else `-1`.
- Total gas equal to total cost (the tank ends exactly empty).
- Total gas below total cost: `-1`.

## Examples
`gas = [1, 2, 3, 4, 5], cost = [3, 4, 5, 1, 2]` → `3`.
Starting at 3: tank 4 - 1 + 5 - 2 + 1 - 3 + 2 - 4 + 3 - 5 = 0, never negative.
`gas = [2, 3, 4], cost = [3, 4, 3]` → `-1`.

## Constraints
- `1 <= n <= 20000`
- `0 <= gas[i], cost[i] <= 100`

## Target complexity
Time O(n), space O(1).
