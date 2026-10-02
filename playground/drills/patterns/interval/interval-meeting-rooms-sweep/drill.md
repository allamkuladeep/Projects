# Meeting rooms: peak overlap by line sweep

**Medium** · Intervals / Sweep Line — sorted +1/-1 events with a running active count

## Goal
Given meetings `[start, end)`, return the fewest rooms that can host them all, which is the largest number of meetings in progress at any instant.
Practise the line sweep: turn intervals into sorted events and keep an active-set count while sweeping.

## Contract
`min_meeting_rooms(intervals: List[List[int]]) -> int`
- Meetings are half-open: one ending at `t` and one starting at `t` can share a room.
- `start < end` for every meeting.

## Edge cases
- No meetings: `0`.
- Back-to-back meetings (`[1, 5]`, `[5, 10]`) need one room.
- Identical meetings each need their own room.
- Input in any order.

## Examples
`intervals = [[0, 30], [5, 10], [15, 20]]` → `2` (`[0, 30)` overlaps each of the others, which do not overlap each other).
`intervals = [[1, 5], [5, 10]]` → `1`.

## Constraints
- `0 <= len(intervals) <= 3000`
- `0 <= start < end <= 10^6`

## Target complexity
Time O(n log n), space O(n).
