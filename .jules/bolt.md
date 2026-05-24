## 2024-05-24 - O(N) loops and expensive url parsing
**Learning:** Using an O(N) list containment check and pop operation scales poorly in crawler loops. In addition, string parsing like `urlparse(url).netloc` takes significant time compared to fast O(1) lookups on sets.
**Action:** Use `collections.deque` with an auxiliary `set` to track queued URLs. Check the set memberships first before executing heavy string parsing operations.
