## 2025-05-15 - Fast Queues and Deferring Heavy Operations
**Learning:** In crawler loops parsing thousands of URLs, O(N) list operations (`pop(0)` and `in queue`) and expensive parsing (`urlparse`) performed synchronously per loop create massive performance bottlenecks, taking execution time from milliseconds to multiple seconds.
**Action:** Always use `collections.deque` and an auxiliary O(1) `set` for lookup, and sequence conditions so cheap boolean checks (`not in set`) short-circuit the execution before hitting heavy string processing.
