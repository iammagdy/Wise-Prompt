## 2024-05-15 - [Initial]
**Learning:** Initializing journal.
**Action:** Keep learning.
## 2024-05-15 - [Crawler Queue Optimization]
**Learning:** In crawler loops with heavy queue loads, O(N) list containment operations mask true algorithmic speed. Using Python `collections.deque` with an auxiliary `set` drops execution time drastically (from 71s to 4s). Additionally, short-circuiting computationally intensive calls like `urlparse` behind fast O(1) set lookups creates significant performance gains.
**Action:** Always pair `collections.deque` with an auxiliary tracking `set` for containment checks in large crawler logic, and order conditionals from least computationally expensive (O(1) lookups) to most (`urlparse`).
