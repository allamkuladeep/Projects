# In-place heapsort with a max-heap

**Medium** · Binary heap — heapify into a max-heap, then repeatedly swap the root to the end

## Goal
Sort `nums` ascending in place with heapsort. Don't call `sorted`, `list.sort`, or `heapq`.
Practise both heap phases: bottom-up max-heapify, then n - 1 rounds of "swap the max to the end of the unsorted prefix and sift down".

## Contract
`heap_sort(nums: List[int]) -> None`

- Mutate `nums` in place; the mutated list is checked and the return value is ignored.
- Use O(1) extra space: the heap lives in the unsorted prefix `nums[:end]`, the sorted values collect in `nums[end:]`.

## Edge cases
- Empty list and single element.
- Already sorted, reverse sorted.
- Many duplicates, negative values.

## Examples
`nums = [4, 1, 3, 9, 7]` → `[1, 3, 4, 7, 9]`.
Max-heapify gives `[9, 7, 3, 1, 4]`; swapping 9 to the end and sifting 4 down gives `[7, 4, 3, 1 | 9]`, and so on.

`nums = []` → `[]`.

## Constraints
- `0 <= len(nums) <= 3000`
- `-10^6 <= nums[i] <= 10^6`

## Target complexity
Time O(n log n), space O(1).
