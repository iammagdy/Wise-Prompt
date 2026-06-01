## 2026-06-01 - [O(1) Set lookups before URL parsing]
**Learning:** In URL crawling loops with a large number of links, performing expensive `urlparse(full_url).netloc` calls prior to checking if a URL is already in the queue or visited set, combined with O(N) list containment checking (`in queue`), causes significant execution time overhead.
**Action:** Always verify `in visited` and `in queued_urls` using O(1) Set membership *before* running expensive string parsing or network domain validations, and replace O(N) list queues with `collections.deque`.
