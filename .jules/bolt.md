## 2025-06-30 - [Optimize recursive_crawl queue data structure]
**Learning:** In crawler loops handling URLs under heavy queue load, O(N) list operations like `queue.pop(0)` and `full_url not in queue` cause severe execution spikes. String operations like `urlparse(full_url).netloc` are also expensive if done before fast containment checks.
**Action:** Switch to `collections.deque` for O(1) pops and introduce an auxiliary `queued_urls` set for O(1) containment lookups. Perform O(1) membership checks before expensive string parsing.
