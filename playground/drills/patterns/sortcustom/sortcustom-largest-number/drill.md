# Largest number from concatenation (custom comparator)
**Medium** · Sorting & custom comparators — order by pairwise concatenation with cmp_to_key
## Goal
Arrange the non-negative integers so their concatenation is the largest possible number, and
return it as a string. Practise writing a comparator that is not a simple key.
## Contract
`largest_number(nums: List[int]) -> str`
- The result has no leading zeros unless it is exactly `"0"`.
## Edge cases
- All zeros returns `"0"`.
- Prefix pairs such as `3` and `30` (`"330" > "303"`, so `3` goes first).
- A single value.
## Examples
`nums = [10, 2]` → `"210"`.
`nums = [3, 30, 34, 5, 9]` → `"9534330"`.
## Constraints
- `1 <= len(nums) <= 1000`
- `0 <= nums[i] <= 10^9`
## Target complexity
Time O(n log n * L), space O(n L), `L` = number of digits.
