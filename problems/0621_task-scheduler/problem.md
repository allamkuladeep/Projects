# 621. Task Scheduler

**Medium** · Heap / Priority Queue → *K-way merge / scheduling with heap*

Each task (a letter) takes one time unit; identical tasks must be at least `n` units apart. The CPU may idle. Return the minimum total time to finish all tasks.

**Example**
```
tasks=["A","A","A","B","B","B"], n=2 -> 8    (A B _ A B _ A B)
tasks=["A","A","A","B","B","B"], n=0 -> 6
```
