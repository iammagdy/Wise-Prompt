## 2023-10-27 - [Algorithmic bottleneck in web crawling queue]
**Learning:** Using a list for a crawling queue where we `pop(0)` and check containment (`url in queue`) results in O(N) operations, which causes severe performance spikes under load. Additionally, checking URL domains with `urlparse` before checking O(1) visited sets wastes CPU time.
**Action:** Always use `collections.deque` for queues and a parallel `set` for containment checks. Always perform O(1) fast-path checks before expensive string parsing.
