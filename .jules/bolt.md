## 2025-06-02 - [Queueing & URL Parsing Overhead]
**Learning:** O(N) list containment checking mixed with expensive string parsing (`urlparse`) in nested loops drastically bottlenecks crawler performance.
**Action:** Use `collections.deque` and an auxiliary set (`queued_urls`) for O(1) queue management, and reorder `if` conditions to perform fast checks before string parsing operations.
