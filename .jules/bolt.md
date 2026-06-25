## 2024-05-18 - Queue Operations in Recursive Crawler
**Learning:** In web crawler loops under heavy link load, using O(N) list operations (`pop(0)` and `link not in queue`) causes execution time to scale exponentially (e.g., from ~0.25s to 126s+ with 10k links).
**Action:** Always use `collections.deque` for O(1) queue popping and maintain an auxiliary `set` (e.g., `queued_urls`) for O(1) containment checks. Perform fast set checks before expensive operations like string parsing (`urlparse`).
