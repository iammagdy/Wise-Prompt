## 2026-06-17 - [recursive_crawl Python Loop Optimization]
**Learning:** Using `if full_url not in visited and full_url not in queued_urls:` *before* running `urlparse(full_url).netloc == base_domain` measurably reduces execution times because O(1) membership checks naturally short-circuit the execution before the relatively expensive URL string parsing.
**Action:** When working with sets/deques and string parsing, always prioritize fast, O(1) membership exclusions at the start of loop conditionals to act as a barrier against executing computationally heavier string logic.
