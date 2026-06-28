## 2024-10-24 - [O(N) List Queue in Crawler Benchmark]
**Learning:** In crawler benchmarks with heavy queue load, O(N) list containment and pop operations cause significant execution time spikes.
**Action:** Switching to collections.deque and an auxiliary set for lookups reduces this to milliseconds. Additionally, perform fast O(1) set membership checks before executing expensive string parsing operations like urlparse(url).netloc.
