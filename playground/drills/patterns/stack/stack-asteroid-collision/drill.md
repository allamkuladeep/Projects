# Asteroid collision

**Medium** · Stack (matching / simulation) — simulate collisions against the stack of survivors

## Goal
Each integer is an asteroid: the absolute value is its size, the sign its direction (positive = right, negative = left).
All move at the same speed. When two meet, the smaller explodes; equal sizes both explode. Return the asteroids left after all collisions, in order.
Practise stack simulation: the stack is the current stable row, and each new asteroid fights the top until it is destroyed or safe.

## Contract
`asteroid_collision(asteroids: List[int]) -> List[int]`

- No asteroid has size 0.
- Asteroids moving in the same direction, or moving apart (left-mover before right-mover), never meet.

## Edge cases
- Empty input returns `[]`.
- Everything can be destroyed: `[8, -8]` returns `[]`.
- A large left-mover can destroy a long run of right-movers.

## Examples
`asteroids = [5, 10, -5]` → `[5, 10]`: `-5` hits `10` and explodes.

`asteroids = [10, 2, -5]` → `[10]`: `-5` destroys `2`, then is destroyed by `10`.

## Constraints
- `0 <= len(asteroids) <= 10000`
- `-1000 <= asteroids[i] <= 1000`, `asteroids[i] != 0`

## Target complexity
Time O(n), space O(n).
