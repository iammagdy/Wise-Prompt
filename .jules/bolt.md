## 2024-06-15 - [Algorithmic Performance: Queue Operations in Web Crawler]
**Learning:** In the `recursive_crawl` function, using O(N) list containment (`in queue`) and pop operations (`queue.pop(0)`) scales poorly under heavy queue load and causes significant execution time spikes.
**Action:** Switched to `collections.deque` for O(1) pops and added an auxiliary `queued_urls` set for O(1) lookups, along with reordering conditional checks to perform fast set membership before expensive string parsing operations (`urlparse`). This massively reduces execution time.
