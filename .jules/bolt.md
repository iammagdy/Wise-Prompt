## 2024-05-27 - [Crawler Queue Performance Fix]
**Learning:** Using a list `pop(0)` and `in` checks in a while loop scales poorly (O(N) operations), causing severe slowdowns for heavy queues in web crawling. Reordering loop conditions to check O(1) sets before running expensive operations like `urlparse()` yields significant performance gains.
**Action:** Always use `collections.deque` and an auxiliary set (`queued_urls`) for queue containment checks when building crawler logic, and perform fast O(1) checks before string parsing in tight loops.
