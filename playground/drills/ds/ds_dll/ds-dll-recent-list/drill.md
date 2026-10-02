# Recently-used list with bounded size

**Medium** · Doubly linked list — move-to-front + evict-from-tail

## Goal
Keep the most recently touched keys in order, at most `capacity` of them. Practise the move-to-front pattern on a sentinel doubly linked list with a key -> node map, the exact machinery inside an LRU cache (without the values).

## Contract
`class RecentList`
- `RecentList(capacity: int)`: empty, `capacity >= 1`.
- `touch(key: int) -> Optional[int]`: if `key` is present, move it to the front and return `None`. Otherwise insert it at the front; if the size then exceeds `capacity`, remove the back (least recent) key and return it, else return `None`.
- `remove(key: int) -> bool`: delete `key`; `False` if absent.
- `items() -> List[int]`: keys from most to least recent.
- `size() -> int`.

## Edge cases
- Touching a present key never evicts.
- With `capacity == 1`, touching a new key evicts the previous one.
- `remove` on an empty list returns `False`.

## Examples
`["RecentList","touch","touch","touch","touch","items","remove","items","touch","touch","items"]`
with args `[[2],[1],[2],[1],[3],[],[1],[],[4],[5],[]]`
→ `[null,null,null,null,2,[3,1],true,[3],null,3,[5,4]]`.
Touching 3 makes `[3,1,2]`, over capacity 2, so 2 is evicted.

## Constraints
- At most 1000 operations, `1 <= capacity <= 64`.
- `0 <= key <= 200`.

## Target complexity
O(1) per touch/remove/size, O(capacity) for items; O(capacity) space.
