## 2024-06-27 - [Crawler Loop Optimization]
**Learning:** In loops handling URLs, executing O(N) list containment checks (`url not in queue`) and expensive string parsing operations like `urlparse(url).netloc` for every URL causes significant execution time spikes under load.
**Action:** Perform fast O(1) set membership checks (e.g., `url not in visited`) using an auxiliary set (`queued_urls`) before executing expensive string parsing operations, and use `collections.deque` for O(1) queue pops.
