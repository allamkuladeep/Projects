# 141. Linked List Cycle

**Easy** · Linked List → *Floyd cycle / middle / intersection*

Return whether the linked list has a cycle. Use O(1) memory.

The harness builds the list from `values`; if `pos >= 0`, the tail is linked back to node index `pos`. To make this testable, your function receives `head` built by the helper below and `pos` is applied by the harness through a small wrapper - so just implement the classic Floyd check.

**Example**
```
values=[3,2,0,-4], pos=1 -> True
values=[1], pos=-1 -> False
```
