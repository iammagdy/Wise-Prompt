## 2024-05-23 - Python O(N) list operations in web crawler loop
**Learning:** In crawler benchmarks with heavy queue load, O(N) list containment and pop operations cause significant execution time spikes. Furthermore, fast O(1) set membership checks should be performed before expensive string parsing operations like `urlparse`.
**Action:** Use `collections.deque` for O(1) pops and an auxiliary `set` for O(1) lookups to reduce algorithmic bottlenecks. Always prioritize O(1) checks before O(N) or expensive operations in heavy loops.
