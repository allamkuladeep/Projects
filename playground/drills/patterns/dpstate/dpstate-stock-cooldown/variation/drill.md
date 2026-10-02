# Stock trading with a transaction fee

**Medium** · State-machine DP — two states, with the fee charged on the sell transition

## Goal
Trade as often as you like (one share at a time, no cooldown), but each completed transaction costs `fee`. Return the maximum profit.
The twist: the cooldown state disappears and the sell transition pays the fee.

## Contract
`max_profit_fee(prices: List[int], fee: int) -> int`

- The fee is paid once per buy-sell pair.

## Edge cases
- Empty or single-day prices return `0`.
- A fee larger than every price rise returns `0`.
- `fee == 0` (any rise is worth taking).

## Examples
`prices = [1, 3, 2, 8, 4, 9], fee = 2` → `8` (buy 1 sell 8, buy 4 sell 9: `(7 - 2) + (5 - 2)`).

`prices = [1, 3, 7, 5, 10, 3], fee = 3` → `6`.

## Constraints
- `0 <= len(prices) <= 20000`
- `0 <= prices[i] <= 1000`, `0 <= fee <= 1000`

## Target complexity
Time O(n), space O(1).
