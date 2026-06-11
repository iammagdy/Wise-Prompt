## 2026-06-11 - Fast path filtering before URL parsing
**Learning:** In crawler loops with heavy queue load, O(N) list containment operations mask the true algorithmic execution time, and `urlparse` string parsing operations are extremely expensive when executed inside hot inner loops. Moving `collections.deque` and an auxiliary `set` for lookup reduces list operational complexity, but testing fast `url not in visited` before `urlparse().netloc` brings substantial time savings.
**Action:** Perform fast O(1) set membership checks before executing expensive string parsing operations.
