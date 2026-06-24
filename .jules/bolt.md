## 2024-05-24 - O(N) operations in url processing queue
**Learning:** O(N) list operations (`in` and `.pop(0)`) combined with expensive string parsing inside nested loops scale very poorly and caused significant delays (e.g. 34s for queue load).
**Action:** Use `collections.deque` and an auxiliary `set` for queues, and always place fast O(1) checks before expensive function calls like `urlparse`.
