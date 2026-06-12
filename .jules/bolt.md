## 2024-06-12 - Crawler Queue Optimization
**Learning:** O(N) list operations (`list.pop(0)` and `value not in list`) in the crawler's queue lead to significant bottlenecks.
**Action:** Use `collections.deque` for O(1) pops and maintain an auxiliary set for O(1) membership lookups to handle heavy crawler loads efficiently. Reorder conditionals to check fast set operations before executing expensive regex/parsing ones.
