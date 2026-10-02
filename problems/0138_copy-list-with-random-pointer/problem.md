# 138. Copy List with Random Pointer

**Medium** · Linked List → *Linked List manipulation*

Each node has `val`, `next` and a `random` pointer to any node (or None). Return a **deep copy**.

Input/output encoding: list of `[val, random_index]` pairs (random_index is None or an index into the list).

**Example**
```
[[7,None],[13,0],[11,4],[10,2],[1,0]] -> same structure, new nodes
```
Node class to use:
```python
class Node:
    def __init__(self, x, next=None, random=None):
        self.val = x; self.next = next; self.random = random
```
