## 2024-05-24 - [Optimize Crawler Loop Data Structures]
**Learning:** The crawler logic heavily relied on an O(N) list containment check (`not in queue`) and `queue.pop(0)`. Also, an expensive string parse (`urlparse().netloc`) occurred before O(1) set exclusions (`not in visited`). This caused huge latency spikes under high queue load.
**Action:** When working with Python queues, always use `collections.deque` paired with an auxiliary `set()` for O(1) containment, and always place O(1) exclusion checks before expensive operations in loops.
