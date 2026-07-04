## 2024-07-04 - [Optimize Crawler Loop in app.py]
**Learning:** Using `urlparse` on every URL in a loop before checking O(1) constraints (like set membership) causes significant performance degradation. Furthermore, checking containment (`in`) on a list queue instead of a set is O(N) and grows very slowly under heavy crawling load.
**Action:** Always use `collections.deque` for queues where elements are popped from the left. Always use an auxiliary set for O(1) queue containment checks. Order condition checks to run the fastest operations first (O(1) lookups before parsing).
