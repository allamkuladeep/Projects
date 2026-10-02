# 875. Koko Eating Bananas

**Medium** · Binary Search → *Binary Search on Answer space*

Koko has `piles` of bananas and `h` hours. Each hour she picks one pile and eats up to `k` bananas from it (finishing a smaller pile wastes the rest of the hour). Return the minimum integer `k` to finish everything within `h` hours.

**Example**
```
piles=[3,6,7,11], h=8 -> 4
piles=[30,11,23,4,20], h=5 -> 30
piles=[30,11,23,4,20], h=6 -> 23
```
**Constraints:** len(piles) <= h <= 10^9.
