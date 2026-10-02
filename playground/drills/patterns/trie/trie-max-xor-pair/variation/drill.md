# Maximum XOR with an element bounded by m

**Hard** · Trie (prefix tree) — offline queries: grow the trie in sorted order

## Goal
For each query `[x, m]`, return the maximum `x XOR nums[j]` over elements with `nums[j] <= m`, or `-1` if no element qualifies.
The twist: sort queries by `m` so the trie only ever contains the allowed elements.

## Contract
`maximize_xor(nums: List[int], queries: List[List[int]]) -> List[int]`
- Values, `x` and `m` are in `[0, 2^16)`. Return answers in the original query order.

## Edge cases
- `m` smaller than every element returns `-1`.
- Several queries with the same `m`.

## Examples
`nums = [0,1,2,3,4], queries = [[3,1],[1,3],[5,6]]` → `[3,3,7]`.
`nums = [5,2,4,6,6,3], queries = [[12,4],[8,1],[6,3]]` → `[15,-1,5]`.

## Constraints
- `1 <= len(nums), len(queries) <= 1000`
- `0 <= nums[j], x, m < 2^16`

## Target complexity
Time O((n + q) * B + q log q), space O(n * B).
