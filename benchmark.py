import time
from urllib.parse import urlparse, urljoin
import collections

def benchmark_crawler_queue_legacy():
    queue = []
    for i in range(20000):
        queue.append(f"http://example.com/{i}")

    start_time = time.time()
    visited = set()
    base_domain = "example.com"
    count = 0
    while queue and count < 1000:
        url = queue.pop(0)
        visited.add(url)
        count += 1
        for i in range(50):
            full_url = f"http://example.com/new_{count}_{i}"
            if urlparse(full_url).netloc == base_domain and full_url not in visited and full_url not in queue:
                queue.append(full_url)
    return time.time() - start_time

def benchmark_crawler_queue_optimized():
    queue = collections.deque()
    queued_urls = set()
    for i in range(20000):
        url = f"http://example.com/{i}"
        queue.append(url)
        queued_urls.add(url)

    start_time = time.time()
    visited = set()
    base_domain = "example.com"
    count = 0
    while queue and count < 1000:
        url = queue.popleft()
        queued_urls.remove(url)
        visited.add(url)
        count += 1

        for i in range(50):
            full_url = f"http://example.com/new_{count}_{i}"
            if full_url not in visited and full_url not in queued_urls:
                if urlparse(full_url).netloc == base_domain:
                    queue.append(full_url)
                    queued_urls.add(full_url)
    return time.time() - start_time

print(f"Legacy: {benchmark_crawler_queue_legacy():.4f}s")
print(f"Optimized: {benchmark_crawler_queue_optimized():.4f}s")
