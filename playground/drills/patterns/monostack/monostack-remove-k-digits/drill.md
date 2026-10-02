# Remove k digits for the smallest number

**Medium** · Monotonic Stack — greedy non-decreasing digit stack

## Goal
Remove exactly `k` digits from the decimal string `num` so the remaining number is as small as possible. Return it without leading zeros.
Practise a monotonic stack used greedily: pop a bigger digit whenever a smaller one arrives and you can still remove.

## Contract
`remove_k_digits(num: str, k: int) -> str`

- `num` has no leading zeros unless it is `"0"`.
- `0 <= k <= len(num)`.
- Return the smallest result as a string with leading zeros stripped; return `"0"` if nothing (or only zeros) is left.

## Edge cases
- `k == len(num)` returns `"0"`.
- `k == 0` returns `num`.
- Already non-decreasing digits: remove from the end.
- Removing creates leading zeros (`"10200", 1` → `"200"`).

## Examples
`num = "1432219", k = 3` → `"1219"`: drop `4`, `3` and one `2`.

`num = "10200", k = 1` → `"200"`.

## Constraints
- `1 <= len(num) <= 10000`
- `0 <= k <= len(num)`

## Target complexity
Time O(n), space O(n).
