## 2024-11-20 - [O(1) Data Structures and Lazy Parsing in Crawler Loops]
**Learning:** In crawler benchmarks with heavy queue load, O(N) list containment and pop operations cause significant execution time spikes. Performing fast O(1) set membership checks before executing expensive string parsing operations like urlparse(url).netloc measurably reduces execution time.
**Action:** Use collections.deque and an auxiliary set for lookups instead of lists for queues. Check O(1) condition before O(N) conditions like parsing.
