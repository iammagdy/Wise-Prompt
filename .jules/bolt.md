## 2024-05-18 - [Web Crawler Optimization]
**Learning:** O(N) list operations like `queue.pop(0)` and `url not in queue` cause significant execution time spikes under heavy crawl loads. Using `collections.deque` and an auxiliary `set` reduces this to milliseconds. Short-circuiting expensive parsing functions (like `urlparse`) with fast O(1) set membership checks measurably improves performance in Python loops.
**Action:** Always prefer `collections.deque` and sets over lists for crawler queue operations, and perform fast checks before expensive operations in core loops.
