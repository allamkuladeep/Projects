# 721. Accounts Merge

**Medium** · Graphs → *Union-Find (DSU)*

Each account is `[name, email1, email2, ...]`. Two accounts belong to the same person if they share an email (names may repeat for different people). Merge accounts; return each as `[name, sorted emails...]` in any order.

**Example**
```
[["John","johnsmith@mail.com","john_newyork@mail.com"],["John","johnsmith@mail.com","john00@mail.com"],["Mary","mary@mail.com"],["John","johnnybravo@mail.com"]]
-> [["John","john00@mail.com","john_newyork@mail.com","johnsmith@mail.com"],["Mary","mary@mail.com"],["John","johnnybravo@mail.com"]]
```
