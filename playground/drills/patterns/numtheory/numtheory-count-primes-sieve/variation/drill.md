# Factorize many numbers with a smallest-prime-factor sieve
**Medium** · Number theory & modular arithmetic — sieve that stores the smallest prime factor
## Goal
Return the prime factorization (with multiplicity, ascending) of every value in `nums`.
The twist: build one smallest-prime-factor table up to `max(nums)` and answer each value in
O(number of factors) instead of trial division.
## Contract
`factorize_all(nums: List[int]) -> List[List[int]]`
- The factorization of `1` is `[]`.
## Edge cases
- Empty `nums` returns `[]`.
- Primes return `[p]`; repeated values are allowed.
## Examples
`nums = [12, 1, 7]` → `[[2, 2, 3], [], [7]]`.
`nums = [10000]` → `[[2, 2, 2, 2, 5, 5, 5, 5]]`.
## Constraints
- `0 <= len(nums) <= 1000`
- `1 <= nums[i] <= 10^4`
## Target complexity
Time O(M log log M + total factors) with `M = max(nums)`, space O(M).
