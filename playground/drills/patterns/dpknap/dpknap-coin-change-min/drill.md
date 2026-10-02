# Coin change: fewest coins

**Medium** · Knapsack / Unbounded — DP over the amount, each coin usable any number of times

## Goal
Return the fewest coins that add up to `amount`, using each denomination as often as you like, or `-1` if it cannot be made.
Practise the unbounded-knapsack table `best[a] = min(best[a - c] + 1)` filled in increasing `a`.

## Contract
`coin_change(coins: List[int], amount: int) -> int`

- `coins` holds distinct positive denominations.
- Returns the minimum number of coins, `0` for `amount == 0`, and `-1` when no combination works.

## Edge cases
- `amount == 0` returns `0`.
- No coin divides into the amount (for example only even coins and an odd amount) returns `-1`.
- Coins larger than the amount.

## Examples
`coins = [1, 2, 5], amount = 11` → `3` (`5 + 5 + 1`).

`coins = [2], amount = 3` → `-1`.

## Constraints
- `0 <= amount <= 4000`
- `1 <= len(coins) <= 6`, `1 <= coins[i] <= 500`, distinct

## Target complexity
Time O(amount * k), space O(amount), where k is the number of coins.
