# Stock trading with cooldown

**Medium** · State-machine DP — hold / sold / rest states rolled day by day

## Goal
`prices[i]` is the stock price on day `i`. Make as many buy-sell transactions as you like, holding at most one share, but after a sale you must wait one day before buying again. Return the maximum profit.
Practise modelling a rule as states and transitions, updated once per day.

## Contract
`max_profit(prices: List[int]) -> int`

- Buy and sell happen at that day's price; you must sell before buying again.
- The day after a sale is a cooldown day (no buy).

## Edge cases
- Empty or single-day prices return `0`.
- Strictly falling prices return `0`.
- Constant prices return `0`.

## Examples
`prices = [1, 2, 3, 0, 2]` → `3` (buy, sell, cooldown, buy, sell).

`prices = [1]` → `0`.

## Constraints
- `0 <= len(prices) <= 20000`
- `0 <= prices[i] <= 1000`

## Target complexity
Time O(n), space O(1).
