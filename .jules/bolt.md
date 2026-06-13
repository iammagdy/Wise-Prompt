
## 2024-06-13 - Crawler Speed Boost with Fast Queues
**Learning:** Using a list for a queue in Python creates an O(N) delay for `pop(0)` and `in` operations, which caused severe slowdowns when crawling web pages with many links. Additionally, checking URL domains with `urlparse` before doing simple O(1) `visited` checks caused large overheads.
**Action:** Switched to `collections.deque` and added an auxiliary `queued_urls` set for O(1) pop and containment lookups. Reordered the conditionals to check O(1) fast paths before doing heavy O(N) operations.
