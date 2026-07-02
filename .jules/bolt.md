## 2025-05-15 - [O(N) List Operations in Queue Processing]
**Learning:** Using lists as queues with `.pop(0)` and `in list` containment checks leads to severe execution time spikes in web crawlers dealing with large volumes of URLs.
**Action:** Always use `collections.deque` for O(1) pops and an auxiliary `set` for O(1) lookup checks inside heavy parsing loops.
