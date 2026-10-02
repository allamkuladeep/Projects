# Stock trading with at most k transactions

**Hard** · State-machine DP — a pair of states per transaction index

## Goal
Make at most `k` buy-sell transactions (one share at a time) and return the maximum profit.
Practise a state machine with `2k` states: after the j-th buy and after the j-th sell.

## Contract
`max_profit_k(k: int, prices: List[int]) -> int`

- A transaction is one buy followed later by one sell; you may not hold two shares.

## Edge cases
- `k == 0` returns `0`.
- Empty prices return `0`.
- `k` larger than `n // 2` (the limit does not bind).

## Examples
`k = 2, prices = [3, 2, 6, 5, 0, 3]` → `7` (buy 2 sell 6, buy 0 sell 3).

`k = 2, prices = [2, 4, 1]` → `2`.

## Constraints
- `0 <= len(prices) <= 1000`, `0 <= prices[i] <= 1000`
- `0 <= k <= 100`

## Target complexity
Time O(n * k), space O(k).
