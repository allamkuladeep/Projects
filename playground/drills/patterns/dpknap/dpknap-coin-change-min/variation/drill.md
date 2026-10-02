# Coin change: count combinations

**Medium** · Knapsack / Unbounded — loop order decides combinations versus permutations

## Goal
Count the multisets of coins that sum to `amount` (order does not matter), modulo `10^9 + 7`.
The twist: iterate coins in the outer loop and amounts forward in the inner loop, so `1 + 2` and `2 + 1` count once.

## Contract
`coin_change_ways(coins: List[int], amount: int) -> int`

- `coins` holds distinct positive denominations, each usable any number of times.
- Returns the count modulo `1_000_000_007`; `amount == 0` has exactly one way (no coins).

## Edge cases
- `amount == 0` returns `1`.
- An amount no combination reaches returns `0`.
- Coins larger than the amount.

## Examples
`coins = [1, 2, 5], amount = 5` → `4` (`5`, `2+2+1`, `2+1+1+1`, `1+1+1+1+1`).

`coins = [2], amount = 3` → `0`.

## Constraints
- `0 <= amount <= 4000`
- `1 <= len(coins) <= 6`, `1 <= coins[i] <= 500`, distinct

## Target complexity
Time O(amount * k), space O(amount).
