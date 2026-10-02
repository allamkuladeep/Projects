# Best time to buy and sell once

**Easy** · Kadane / running best — running minimum and best difference

## Goal
`prices[i]` is the price on day `i`. Buy on one day and sell on a later day; return the largest profit, or `0` if no trade earns money.
Practise the running-best template: the best sale ending today uses the cheapest earlier day.

## Contract
`max_profit(prices: List[int]) -> int`
- At most one trade; selling must happen after buying.

## Edge cases
- Empty list or a single price returns `0`.
- Strictly falling prices return `0`.
- Equal prices return `0`.

## Examples
`prices = [7, 1, 5, 3, 6, 4]` → `5` (buy at 1, sell at 6).
`prices = [7, 6, 4, 3, 1]` → `0`.

## Constraints
- `0 <= len(prices) <= 20000`
- `0 <= prices[i] <= 10^4`

## Target complexity
Time O(n), space O(1).
