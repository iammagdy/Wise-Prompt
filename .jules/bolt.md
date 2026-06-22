
## 2024-06-22 - [Algorithmic bottleneck in URL Crawling]
**Learning:** Using `pop(0)` and `in queue` checks on a standard Python list created a severe O(N) bottleneck that dominated execution time under load. Additionally, checking `urlparse(full_url).netloc` before checking `full_url not in visited` incurred heavy string-parsing overhead for URLs that were already processed.
**Action:** Always use `collections.deque` and an auxiliary `set` for queues where membership checking is required, reducing time complexity from O(N) to O(1). Order conditional checks in loops so that fast O(1) operations (like set membership) short-circuit before expensive operations (like `urlparse`).
