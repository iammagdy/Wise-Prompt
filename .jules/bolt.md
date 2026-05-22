## 2024-05-18 - [Web Crawler Optimization]
**Learning:** O(N) list operations (`list.pop(0)`, `x in list`) and slow string parsing (`urlparse`) inside inner loops tracking thousands of URLs cause massive execution time spikes in `recursive_crawl` (from ~6s to ~3s for 10k links).
**Action:** Use `collections.deque` for O(1) popping, maintain an auxiliary `set` for O(1) membership checking, and reorder `if` conditions to perform fast set checks *before* expensive string parsing.
