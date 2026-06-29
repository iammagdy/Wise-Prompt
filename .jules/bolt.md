## 2026-06-29 - Heavy Queue Load Bottleneck in Crawler
**Learning:** In the web crawler logic, using standard lists for the queue and performing O(N) `queue.pop(0)` and `url not in queue` containment checks on every iteration caused massive performance spikes (seconds instead of milliseconds).
**Action:** Use `collections.deque` for O(1) popping from the front, combined with an auxiliary `queued_urls` set for O(1) containment checks. Always perform fast set membership checks before executing expensive operations like `urlparse`.
