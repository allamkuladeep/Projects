# Keep at most k copies (sorted, in place)

**Medium** · Read/Write pointers (in-place) — compare against the written prefix `nums[w - k]`

## Goal
`nums` is sorted ascending. Keep at most `k` copies of each value, in place and in order, then shrink the list to the kept prefix. The mutated list is what gets checked.
Practise the generalised dedupe: the write pointer decides from the last `k` written values.

## Contract
`keep_at_most_k(nums: List[int], k: int) -> None`
- `k >= 1`. Mutate `nums` and finish with `del nums[w:]`. Do not rebind `nums`.

## Edge cases
- Empty list stays empty.
- `k == 1` is classic "remove duplicates from sorted array".
- No value repeats more than `k` times: unchanged.
- One value repeated many times.

## Examples
`nums = [1, 1, 1, 2, 2, 3], k = 2` becomes `[1, 1, 2, 2, 3]`.
`nums = [1, 1, 1], k = 1` becomes `[1]`.

## Constraints
- `0 <= len(nums) <= 20000`, sorted ascending
- `-10^4 <= nums[i] <= 10^4`
- `1 <= k <= 4`

## Target complexity
Time O(n), space O(1).
