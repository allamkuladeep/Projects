# 146. LRU Cache

**Medium** · Design & Simulation → *Data-structure Design*

Design an LRU cache: `LRUCache(capacity)`, `get(key)` returns the value or -1, `put(key, value)` inserts/updates and evicts the least-recently-used key when over capacity. Both operations must be **O(1)**.

**Example**
```
LRUCache(2); put(1,1); put(2,2); get(1)->1; put(3,3) (evicts 2); get(2)->-1; put(4,4) (evicts 1); get(1)->-1; get(3)->3; get(4)->4
```
*Apple 6-month frequency 100%. Microsoft asks implementation-heavy variants (TTL, LFU). Implement it with a hash map + doubly linked list; `OrderedDict` is fine to mention but write the raw version once.*
