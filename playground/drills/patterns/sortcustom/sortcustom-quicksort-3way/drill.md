# Randomized 3-way quicksort (in place)
**Medium** · Sorting & custom comparators — random pivot, Dutch-flag partition into < = >
## Goal
Sort `nums` in place in ascending order with quicksort. Practise random pivot selection and the
3-way partition that keeps equal keys out of the recursion. The mutated list is checked; the
return value is ignored.
## Contract
`quick_sort(nums: List[int], rng: random.Random) -> None`
- `rng` is a seeded `random.Random`; use `rng.randint(lo, hi)` (or any `rng` method) to pick pivots. Any correct sort is accepted, whatever the pivots.
- Mutate `nums`; do not rebind it. Do not call `sorted()` or `list.sort()`.
## Edge cases
- Empty list or one element.
- Many duplicates (all equal values must not cause quadratic time).
- Already sorted or reverse-sorted input.
## Examples
`nums = [3, 1, 2]` becomes `[1, 2, 3]`.
`nums = [5, 5, 5, 1, 5]` becomes `[1, 5, 5, 5, 5]`.
## Constraints
- `0 <= len(nums) <= 2000`
- `-10^9 <= nums[i] <= 10^9`
## Target complexity
Time O(n log n) expected, space O(log n) expected.
