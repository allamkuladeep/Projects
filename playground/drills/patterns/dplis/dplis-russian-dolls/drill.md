# Russian doll envelopes

**Hard** · LIS / subsequence DP — reduce a 2-D chain to a 1-D LIS with a sort trick

## Goal
Envelope `[w, h]` fits inside another if both its width and height are strictly smaller. Return the largest number of envelopes you can nest.
Practise turning a 2-D ordering into LIS: sort by width ascending and height descending, then run patience sorting on heights.

## Contract
`max_envelopes(envelopes: List[List[int]]) -> int`

- Each envelope is `[width, height]`; rotation is not allowed.
- Returns the length of the longest chain with strictly increasing width and strictly increasing height.

## Edge cases
- No envelopes returns `0`.
- Identical envelopes nest only once.
- Many envelopes with the same width (only one of them can be used).

## Examples
`envelopes = [[5, 4], [6, 4], [6, 7], [2, 3]]` → `3` (`[2,3]` → `[5,4]` → `[6,7]`).

`envelopes = [[1, 1], [1, 1], [1, 1]]` → `1`.

## Constraints
- `0 <= len(envelopes) <= 5000`
- `1 <= w, h <= 10^5`

## Target complexity
Time O(n log n), space O(n).
