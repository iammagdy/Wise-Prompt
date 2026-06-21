## 2024-05-18 - [Web Crawler Queue Optimization]
**Learning:** In crawler loops with heavy queue loads, O(N) list containment (`in queue`) and O(N) `pop(0)` operations cause severe execution time spikes. Also, doing string operations (like `urlparse`) before O(1) set membership checks wastes cycles on duplicate elements.
**Action:** Use `collections.deque` for O(1) pops, maintain an auxiliary `set` for O(1) membership lookups, and always perform cheap O(1) set membership checks before expensive string operations.
