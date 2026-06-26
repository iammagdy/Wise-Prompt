## 2023-10-27 - O(N) list operations in web crawler queue
**Learning:** Using `queue.pop(0)` and `url not in queue` on Python lists scales terribly (O(N)) when a web crawler queue grows to thousands of elements, causing massive execution time spikes in `recursive_crawl`.
**Action:** Always use `collections.deque` for queues (O(1) pops) and an auxiliary `set` (like `queued_urls`) for O(1) containment checks when managing URLs. Also check containment BEFORE expensive string parsing like `urlparse`.
