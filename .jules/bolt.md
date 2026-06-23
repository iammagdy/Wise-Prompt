## 2024-05-24 - recursive_crawl Bottlenecks
**Learning:** O(N) list operations on arrays that act as queues (`queue = [start_url]`, `queue.pop(0)`, `url not in queue`) dramatically increase execution time during deep crawls or heavily linked pages.
**Action:** Use `collections.deque` and an auxiliary `set()` to achieve O(1) performance for these operations.

## 2024-05-24 - Expensive Parsing operations
**Learning:** String parsing such as `urlparse(full_url).netloc` takes significantly more time than set containment checks.
**Action:** Fast-fail containment checks (`full_url not in visited`) before running expensive functions.
